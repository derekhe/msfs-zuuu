// ZUUU airport WASM. One update clock for all signs. Stand registration only.
// Reads the simulated player's aircraft. No aircraft writes, ATC commands or file I/O.
// The target is the airport Parking reference point for the user plane in MSFS.
#include <cstdint>
#include <cmath>
#include <MSFS/MSFS.h>
#include <MSFS/MSFS_AirportContext.h>
#include <MSFS/MSFS_Vars.h>

namespace {
struct Spot {
    int id;
    double lat, lon, heading, metreEast, metreNorth, fwdE, fwdN;
};
#include "gate_data.h"
enum Mode { Blank=0, Track=1, Ease=2, Stop=3, Docked=4, Past=5, Offset=6 };
struct Display {
    int gate, mode, dm, error, bars;
};
enum { Latitude, Longitude, Course, IsDown, Speed, Inputs };
static const char* const inputs[Inputs] = {
    "PLANE LATITUDE","PLANE LONGITUDE","PLANE HEADING DEGREES TRUE","SIM ON GROUND","GROUND VELOCITY"
};
static const char* const unitText[Inputs] = {"degrees","degrees","degrees","bool","knots"};
enum { Gate, Message, Range, Lateral, Bars, Outputs };
static const char* const names[Outputs] = {"CTU_ZUUU_GATE","CTU_ZUUU_STATUS","CTU_ZUUU_DECIMETRES","CTU_ZUUU_OFFSET","CTU_ZUUU_BARS"};
FsUnitId units[Inputs], numberUnit;
FsAVarId vars[Inputs];
FsLVarId signals[Outputs];
int previous[Outputs];
float timer=0;
bool ready=false;

double absval(double x) { return x<0?-x:x; }
Display guidance(double lat,double lon,double hdg,double down,double speed,int last) {
    if(!(down>0.5 && absval(speed)<22.0 && lat>30 && lat<31 &&
          lon>103 && lon<105 && hdg>=-0.5 && hdg<=361.)) return {};
    double best=1.e6;
    Display d={};
    for (const auto& s:gates) {
        double n=(lat-s.lat)*s.metreNorth;
        double e=(lon-s.lon)*s.metreEast;
        if(absval(n)>102.0 || absval(e)>102.0)continue;
        double a=absval(s.heading-hdg);
        if(a>180.)a=360.-a;
        const bool keep=s.id==last;
        if(a>(keep?36.:29.))continue;
        // Along is positive while approaching the stop point. Right is pilot-right.
        double along=-(n*s.fwdN+e*s.fwdE);
        double right=e*s.fwdN-n*s.fwdE;
        if(along < (keep?-9.:-5.) || along > (keep?92.:84.))continue;
        double gateWidth=4.55+(along>0?along*.081:0.)+(keep?.85:0);
        if(absval(right)>gateWidth)continue;
        double rank=absval(along)+4.15*absval(right)+a*.363-(keep?6.5:0.);
        if(rank>=best)continue;
        best=rank;
        d.gate=s.id;
        d.dm=along<=0?0:static_cast<int>(along*10+.5000001);
        d.error=absval(right)<.19?0:(right<0?-1:1);
        d.bars=along>13.?0:along<=0?13:13-static_cast<int>(along+.0001);
        if(along<-.46)d.mode=Past;
        else if(absval(right)>1.88 && along<7.5)d.mode=Offset;
        else if(along<=.38) {
            d.mode=(absval(speed)<.16 && absval(right)<.56 && a<4.5)?Docked:Stop;
        } else if(along<6.51 || (along<18. && absval(speed)>3.8) || absval(speed)>9.3)d.mode=Ease;
        else d.mode=Track;
    }
    return d;
}
void update(int k,int value) {
    if(previous[k]==value || signals[k]==FS_VAR_INVALID_ID || numberUnit==FS_INVALID_UNIT)return;
    if(fsVarsLVarSet(signals[k],numberUnit,static_cast<double>(value))==FS_VAR_ERROR_NONE)previous[k]=value;
}
void show(Display d) {
    if(previous[Gate]!=d.gate)update(Gate,0);
    update(Range,d.dm);update(Lateral,d.error);update(Bars,d.bars);
    update(Message,d.mode);update(Gate,d.gate);
}
bool bindAirport() {
    numberUnit=fsVarsGetUnitId("number");
    bool ok=numberUnit!=FS_INVALID_UNIT;
    for(int i=0;i<Inputs;i++){
        units[i]=fsVarsGetUnitId(unitText[i]);
        vars[i]=fsVarsGetAVarId(inputs[i]);
        if(vars[i]<=FS_VAR_AVAR_NONE||units[i]==FS_INVALID_UNIT)ok=false;
    }
    for(int i=0;i<Outputs;i++){
        signals[i]=fsVarsRegisterLVar(names[i]);
        if(signals[i]==FS_VAR_INVALID_ID)ok=false;
        previous[i]=-1000;
    }
    show({});
    return ok;
}
}
extern "C" {
MSFS_CALLBACK bool AirportInit(FsWasmAirportContext* ctx) {
    if(!ctx || ctx->ICAO[0]!='Z'||ctx->ICAO[1]!='U'||ctx->ICAO[2]!='U'||ctx->ICAO[3]!='U')return false;
    timer=0; ready=bindAirport();
    return true;
}
MSFS_CALLBACK bool AirportUpdate(FsWasmAirportContext*,float dt) {
    // A bad/late input never implies permission to move. Turn the display off and retry.
    if(!(dt>0.f))return true;
    timer+=dt;
    if(timer<(ready?.08333f:2.f))return true;
    timer=0.f;
    if(!ready){ready=bindAirport();return true;}
    double v[Inputs]={};
    for(int i=0;i<Inputs;i++) {
        if(fsVarsAVarGet(vars[i],units[i],{},&v[i],FS_OBJECT_ID_USER_AIRCRAFT)!=FS_VAR_ERROR_NONE ||
           !std::isfinite(v[i])){show({});ready=false;return true;}
    }
    show(guidance(v[0],v[1],v[2],v[3],v[4],previous[Gate]));
    return true;
}
MSFS_CALLBACK bool AirportKill(FsWasmAirportContext*) {
    show({});ready=false;timer=0;
    return true;
}
}
