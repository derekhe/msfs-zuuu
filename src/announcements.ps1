# Locally rendered offline speech. Do not record the user's audio.
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Speech
$dest=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../assets/voice'))
[IO.Directory]::CreateDirectory($dest) | Out-Null
$voice = [System.Speech.Synthesis.SpeechSynthesizer]::new()
$cn=($voice.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Culture.Name -eq 'zh-CN' -and $_.Enabled } | Select-Object -First 1).VoiceInfo.Name
$en=($voice.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Culture.Name -eq 'en-US' -and $_.Enabled } | Select-Object -First 1).VoiceInfo.Name
try {
 if (!$cn -or !$en) {throw 'No compatible offline voice pair was found.'}
 $v = @(
 @('welcome',$cn,-1,'各位旅客，您好。欢迎您来到成都双流国际机场。请您妥善保管好随身物品。谢谢。'),
 @('welcome_en',$en,-1,'Ladies and gentlemen, welcome to Chengdu Shuang Liu International Airport. Please keep your personal belongings with you at all times. Thank you.'),
 @('gates',$cn,-1,'各位旅客请注意。请留意航班信息显示屏，确认您所乘航班的登机口，和登机时间。祝您旅途愉快。'),
 @('gates_en',$en,-1,'May I have your attention, please. Please check the flight information screens, for your boarding gate and boarding time. Thank you.'),
 @('claim',$cn,-1,'各位旅客，您好。领取托运行李时，请核对行李牌号码，以免错拿。谢谢您的配合。'),
 @('claim_en',$en,-1,'Ladies and gentlemen, when collecting your baggage, please check the number on your baggage tag. Thank you.'),
 @('move',$cn,0,'请站稳，扶好。前方即将到达，请注意脚下安全。'),
 @('move_en',$en,0,'Please hold the handrail, and watch your step.'),
 @('people',$cn,0,'快看，窗外有一架飞机。现在几点了？时间还早，我们去喝杯咖啡吧。行李箱我来拿。你坐哪儿？那边有两个靠窗的位置。你想吃点什么？这个味道不错。等我一下，我去买两瓶水。好的，到了以后给我打个电话。我们在楼下等你。'),
 @('people_en',$en,0,'Do we have a little time before our flight? I think we can go and get some coffee. Just a moment please. I have the tickets. There are two seats over there, next to the window. Would you like something to drink? Can you see the departure time on the screen?')
 )
 foreach($row in $v){
  $voice.SelectVoice($row[1])
  $voice.Rate=$row[2]
  $voice.SetOutputToWaveFile((Join-Path $dest ($row[0]+'.wav')))
  $voice.Speak($row[3])
  $voice.SetOutputToNull()
 }
 Write-Output "$cn, $en"
} finally {$voice.Dispose()}

