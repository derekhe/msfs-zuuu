# 从源文件生成双流机场

## 环境

在项目根目录使用 64 位 PowerShell 7。这里的本机配置为 Blender 5.2 LTS、MSFS 2024 SDK 1.7.3、Steam 版模拟器与 work/env 中的 Python。SDK 编译需已安装并初始化过的模拟器。程序会覆盖本项目生成的模型、地景包和检查记录，手工改动先单独保存。不会安装到 Community 或关闭运行中的游戏。

基础依赖是 NumPy、SciPy、Shapely 2.1 以上、pyproj、Pillow、networkx 和 fontTools。图集需要 ImageMagick 7。文字使用 Windows 里的中文和拉丁字体。制作试听和短片另需 FFmpeg。若要重新解析原始资料，需要另装 osmium 或 PyMuPDF。保留 assets、data 及现成的 modelLib/texture 目录时不必下载原始资料。

## 生成

```powershell
# 本机 Steam 和默认 SDK 目录
./src/rebuild.ps1 -Steam

# 图集源或标牌有变化时同时重做材质
./src/rebuild.ps1 -Steam -Materials

# 仅生成 Blender 工程、SDK 输入和检查导出模型
./src/rebuild.ps1 -SkipCompile

# 仅检查已编译的输出，不重写 ZIP
./src/rebuild.ps1 -VerifyOnly
```

其他安装方式去掉 -Steam。路径通过 -Python、-SDK、-Blender 传入。SDK 安装目录含空格时需在参数值两侧加引号。构建期间不要打开游戏。图集定义在 src/materials.py、src/graphics.py、src/boards.py 及相关模块，图像源在 assets/boards，模型按米建造，局部 Y 轴沿 02 跑道方向。

1. src/build.py 根据已归档的坐标、轮廓和建模脚本生成 work/airport.pkl、门店、机位与停车几何记录。只使用本地产生的缓存。
2. src/msfs.py 把场景分组、导出 glTF、LOD、纹理引用、交互对象、机场 XML 和项目文件，随后用本地 SDK 的 bglcomp.xsd 检查机场 XML。
3. Blender 在后台执行 src/blender.py。routes save 检查动线并打包 ZUUU.blend。fromgltf bridgecheck 导回游戏源模型并检查廊桥层级、运动姿态和门位。独立渲染时加 test night render 再指定相机名、宽度、采样数、文件前缀，四项用冒号连接。例如 B109:1280:16:NightTest-。当前渲染预设使用 NVIDIA OptiX。
4. SDK 从 MSFS/ZUUU.xml 重新编译。错误报告在 MSFS/_PackageInt/_RPTErrors.xml。src/verify.py 读取编译结果，检查图层、排除范围、机位、路网、碰撞、音频和资源索引等。通过 --zip 生成 ZUUU-MSFS2024.zip 并逐个校对包内文件散列。检查记录见 data/verification.json。SDK 会写入时间戳，不同构建的压缩包散列可能不同。

## 可选素材处理

- 公共停车图解析由 src/transit_plan.py 和 src/transit_edges.py 完成。常规构建直接读取 data/park-stalls.json 和 data/park-edges.json。若重新测图须检查校准点、图层和坐标单位。
- src/announcements.ps1 用 Windows 离线语音生成中英文原声，需要 zh-CN 和 en-US。用虚拟环境按顺序运行 src/soundscape.py、src/street_sound.py、src/public_sound.py 重做混音。默认重用 assets/ambience 中现有 WAV。原生地景发声点配置在 src/ambience.py，Blender 中音源挂接在 src/speakers.py。
- src/casepath.py 与 src/reclaim.py 定义转盘尺寸、路径和行李。src/conveyor_export.py 导出 MSFS 绑定动画，src/conveyor_view.py 为 Blender 建立独立可编辑曲线并检查导回的滑板和箱体。src/claim_film.py 生成同步混音。制作影片时，导回场景参数用 fromgltf test night claimfilm，完成所有帧后执行 src/film.py claim15 ZUUU-T2-Arrivals。
- src/fitplane.py、src/dockshow.py、src/dock_sound.py 和 src/film.py 负责 109 号机位对接短片。短片、试验飞机与额外相机不会作为静态机模占用游戏停机位。
- 原始点位及参考图来源见 [资料索引](REFERENCES.md)。模拟器实机检查步骤及限制见 [说明](README.md)。


## 0.16 至 0.19 的增量

- T1 行李厅和到达商业段使用 src/t1_reception.py、src/north_food.py、src/north_art.py 和 src/arrival_doors.py。蜀锦长廊用 src/silk_gallery.py、src/brocade_art.py。T1 到达影片的 Blender 参数是 fromgltf test night silkfilm。960 帧完成后运行 src/film.py silk16 ZUUU-T1-Arrivals。播放速度为 24 帧每秒。
- 停靠引导由 src/guide_plan.py 生成各机位参考位置。src/rebuild.ps1 会调用 src/build_guidance.ps1，用 SDK 自带工具链把 src/airport_guidance.cpp 编译为机场 WASM，再由 Node.js 运行 src/guide_test.cjs。这里使用 Node.js 22。游戏加载已编译文件即可，玩家无需自行安装 Node.js。src/guide_check.py 负责离线显示条件检查。Blender 中 266 号相机可查看第 1 至 384 帧的演示轨迹。
- 机位引导只读玩家机地理位置、真航向、是否着地及地速，写入 5 个独立的 CTU_ZUUU 局部变量。按每秒约 12 次的频率计算接近过程。查看 data/guidance-replay.json 和 data/guide-conditions.json 可了解离线测试范围。
- 廊桥媒体规格见 data/bridge-signs.json。src/pier_art.py 负责图文合成，src/pier_media.py 负责尺寸、布局及检查。高架车辆几何与行驶曲线由 src/drive_geo.py、src/drive_plan.py 生成，src/drive_export.py 输出游戏动画，src/drive_view.py 和 src/drive_check.py 用于导回及接地检查。到达层和高架的独立混音可用 src/arrival_sound.py 和 src/drive_sound.py 再生。
- 复用已有图片、音视频和 data/panoramas.json 时运行下方导览命令即可。复制地图数据、搜索和媒体链接仅用于本地查看，不会发起导航订阅、地图或账号请求。全景由完整工程用 Cycles 生成，保留了 Blender 展示用物体与灯光。需要重新渲染时可在命令末尾加两个短横线和所选位置名。程序默认重用已经存在的球面图，并把本次可用的位置写入索引。

~~~powershell
# 可选，重新渲染缺失的 4096 × 2048 全景
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python-exit-code 1 ZUUU.blend -P src/visit_panoramas.py

# 重新生成本地导览，并另存含影片、图集、环境声和说明的压缩包
work/env/Scripts/python.exe src/visit_plan.py --zip
~~~

src/visit_routes.py 将跑道节点及其他等待点从可用路网中移除，再为 185 个机位计算通往四个指定等待点的几何连通路径。每个跑道方向只选距该端近的一个等待点。前端使用这些路径树绘图。航站楼里展示的是独立的步行样段。src/visit_gallery.js 直接将等距柱状图投影成可转动的视窗，支持 WebGL 和 CPU 备用模式。导览不会读写游戏或 Community 文件。

