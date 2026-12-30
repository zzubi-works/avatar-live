---
icon: Help
keywords: 오류 에러 안됨 안돼요 먹통 검은 화면 소리 없음 렉 느림 분홍색 고장 문의 버그
related: 05-find-and-undo, 93-updates-and-backup, 13-license
---
# 문제 해결

증상을 골라 위에서부터 하나씩 해 보세요. 설정이 어디 있는지 모르겠으면 앱에서 [[Ctrl+F]]를 눌러 이름으로 찾습니다.

## 켜기와 아바타 {#start}

<details markdown="1"><summary>앱이 켜지다가 멈춥니다</summary>

1. [[Shift]]를 누른 채 앱을 켭니다. 웹캠과 마이크 없이 시작합니다.
2. 켜지면 {icon:Input} 장치에서 하나씩 켜 보며 무엇이 문제인지 찾습니다.
3. 그래도 멈추면 다른 아바타로 시작해 봅니다.

</details>

<details markdown="1"><summary>파일이 변경되었다고 나옵니다</summary>

BOOTH 구매 내역에서 ZIP을 다시 받아 새 폴더에 풀고 켭니다. 백신이 파일을 지웠다면 그 폴더를 검사에서 빼 주세요. 아바타와 설정은 그대로 남습니다.

</details>

<details markdown="1"><summary>아바타가 화면에 없습니다</summary>

[[Ctrl+3]]을 눌러 온몸이 보이게 맞춥니다. 그래도 없으면 {icon:Menu} 메뉴 창의 `⋯`에서 「카메라 시작 뷰로」를 누릅니다. 마지막으로 같은 곳의 「모두 초기화」를 누릅니다. 의상, 표정, 자리, 크기도 처음으로 돌아갑니다.

</details>

<details markdown="1"><summary>일부가 분홍색이거나 보이지 않습니다</summary>

Unity 프로젝트에서 그 부분의 재질과 셰이더를 확인한 뒤 [다시 만듭니다](02-avatar-exporter.md#again). 특정 셰이더는 {icon:Settings} 설정의 「성능」에서 「렌더 모드」를 바꾸면 보이기도 합니다.

</details>

<details markdown="1"><summary>머리카락이나 옷이 엉켰습니다</summary>

{icon:Menu} 메뉴 창의 `⋯`에서 「초기화」를 누릅니다.

</details>

## 얼굴과 손 {#tracking}

<details markdown="1"><summary>웹캠이 켜지지 않습니다</summary>

1. 디스코드, Zoom, OBS처럼 카메라를 쓰는 앱을 끕니다.
2. Windows 설정에서 앱이 카메라를 쓸 수 있게 되어 있는지 봅니다.
3. 카메라를 다시 꽂고 {icon:Input} 장치의 「웹캠」에서 다시 고릅니다.

다른 앱과 같이 쓰려면 [「웹캠 공유」](30-webcam.md#share)를 켭니다.

</details>

<details markdown="1"><summary>켰는데 아바타가 움직이지 않습니다</summary>

{icon:Input} 장치의 「트래킹 소스」에서 움직이지 않는 부위가 내가 연결한 장비로 되어 있는지 봅니다. 자세가 걸려 있으면 [자세를 풉니다](05-avatar-menu.md#poses).

</details>

<details markdown="1"><summary>얼굴이 옆을 보고 있습니다</summary>

정면을 보고 「웹캠」의 「정면 보정」을 누릅니다.

</details>

<details markdown="1"><summary>윙크가 안 되거나 눈이 덜 감깁니다</summary>

{icon:Motion} 동작의 얼굴에서 「깜빡임」의 방식을 「스마트」로 바꿉니다. 덜 감기면 [「자동 얼굴 설정」](35-tune-face.md#auto)을 합니다.

</details>

<details markdown="1"><summary>손이 떨리거나 팔이 뒤틀립니다</summary>

「트래킹 소스」의 「손 떨림 보정」을 높입니다. 팔이 뒤틀리면 [「거리 보정」](36-tune-body.md#arms)을 다시 합니다.

</details>

<details markdown="1"><summary>iPhone이나 다른 앱의 움직임이 안 들어옵니다</summary>

1. 두 기기가 같은 Wi-Fi에 있는지 봅니다.
2. 「방화벽에서 허용」이 보이면 누릅니다.
3. 안 보이면 Windows 보안의 방화벽에서 들어오는 연결을 모두 막아 두었는지 보고, 막혀 있으면 풉니다.

</details>

## 방송과 녹화 {#output}

<details markdown="1"><summary>OBS에 Spout2 Capture가 없습니다</summary>

[OBS용 플러그인](41-obs.md#connect)을 설치하고 OBS를 껐다 켭니다.

</details>

<details markdown="1"><summary>OBS에서 아바타 뒤가 검습니다</summary>

{icon:Output} 출력 맨 위의 「배경」에서 「아바타만」을 고르고, OBS의 Spout2 Capture에서 알파를 쓰는 합성 방식을 고릅니다. 순서는 [투명하게 겹치기](41-obs.md#alpha)에 있습니다.

</details>

<details markdown="1"><summary>디스코드나 Zoom에 카메라가 안 나옵니다</summary>

그 프로그램을 트레이에서 완전히 끈 뒤 다시 켭니다. 그래도 없으면 {icon:Output} 출력의 「가상 카메라」를 눌러 펼치고, 「설치…」나 「다시 등록…」이 나오면 누릅니다.

</details>

<details markdown="1"><summary>방송에 나가는 모습이 내 화면과 다릅니다</summary>

카메라를 여러 대 쓰면 방송 중인 카메라의 화면이 나갑니다. 앱 위쪽의 방송 표시를 눌러 [지금 나가는 화면](09-output.md#what-is-sent)을 확인하세요.

</details>

<details markdown="1"><summary>녹화가 안 되거나 멈춥니다</summary>

저장할 드라이브에 빈 곳이 있는지 봅니다. 그래픽 드라이버를 새것으로 바꾸고, `동영상\Avatar Live` 폴더에 파일을 만들 수 있는지도 확인하세요. Windows N 버전이라면 미디어 기능 팩을 설치해야 합니다.

</details>

## 디스코드 화면 공유 {#share}

<details markdown="1"><summary>목록에 Avatar Live가 없습니다</summary>

{icon:Output} 출력에서 「디스코드」의 스위치를 켠 뒤, 디스코드의 애플리케이션 칸에서 Avatar Live Share Output을 찾습니다.

</details>

<details markdown="1"><summary>게임 화면이 검게 나옵니다</summary>

게임을 테두리 없는 창 모드로 바꿉니다. Avatar Live를 관리자 권한으로 켰다면 보통으로 다시 켭니다.

</details>

<details markdown="1"><summary>소리가 안 나가거나 통화 소리가 되돌아옵니다</summary>

[소리가 안 날 때](44-discord-share.md#sound)를 차례로 확인합니다. 되돌아오면 Windows의 기본 장치가 평소 듣는 헤드폰인지 봅니다.

</details>

## 후원과 채팅 반응 {#broadcast}

<details markdown="1"><summary>후원이 와도 아바타가 반응하지 않습니다</summary>

1. {icon:Broadcast} 방송 창의 「연결」에서 그 플랫폼이 연결되어 있는지 봅니다. 로그인이 풀렸으면 다시 로그인합니다.
2. 「인터랙션」에서 그 반응이 켜져 있는지, 최소 금액이 맞는지 봅니다.
3. 반응의 `▶`를 눌러 봅니다. 여기서도 안 나오면 물건이나 그림이 비어 있는지 봅니다.
4. 방금 나온 반응은 정해 둔 시간이 지나야 다시 나옵니다.

</details>

<details markdown="1"><summary>디스코드에서 친구에게 앱이 꺼져 있다고 나옵니다</summary>

Avatar Live가 켜져 있고 「연결」의 「디스코드」가 켜져 있어야 합니다. 그 채널이 [연결된 채널](51-discord-friends.md#connect)인지도 확인하세요.

</details>

## 함께 방송하기 {#session}

<details markdown="1"><summary>친구의 방에 들어가지지 않습니다</summary>

먼저 모두 최신 버전인지 봅니다. 5.0.2 이하는 5.1.0과 연결되지 않습니다. 그다음 방을 연 사람이 서버를 켰는지, 주소와 포트, 비밀번호가 맞는지 봅니다. 집 밖의 친구라면 [연결이 안 될 때](09-session.md#trouble)의 안내를 따라 하세요.

</details>

<details markdown="1"><summary>상대가 다른 아바타로 보입니다</summary>

상대가 아바타를 보내는 데 동의했는지 봅니다. 보내는 것이 허락되지 않은 아바타는 대신하는 아바타로 보입니다.

</details>

## 느리거나 흐릴 때 {#slow}

위에서부터 하나씩 해 보고, 나아지면 멈춥니다.

1. {icon:Output} 출력의 「화질」에서 해상도를 한 단계 낮춥니다.
2. {icon:Effects} 효과에서 켜진 것을 하나씩 꺼 봅니다.
3. 카메라마다 따로 보내는 것을 끕니다.
4. {icon:Input} 장치의 「트래킹 품질」을 「균형」이나 「절약」으로 바꿉니다.

화면이 뿌옇다면 {icon:Effects} 효과에서 빛이 번지는 효과와 흐림을 약하게 합니다. 더 자세한 것은 [가볍게 쓰기](92-performance.md)에 있습니다.

## 그래도 안 되면 알려 주세요 {#report}

1. 문제가 생긴 바로 뒤에 {icon:Settings} 설정의 「진단」을 누르고 「오류 리포트 보내기」를 누릅니다.
2. 무엇을 하다가 어떻게 되었는지 적습니다. 쓰는 장비와 아바타 종류도 적으면 더 빨리 찾습니다.
3. 답을 받고 싶으면 연락처를 적고 보냅니다.

    ![오류 리포트 창](img/g-320.png#3x4)

> 🔒 오류 리포트는 보내기를 누를 때만 전송됩니다. 적은 글과 함께 진단 정보가 전송됩니다.

## 되는 것과 안 되는 것 {#support}

| 종류 | 되는 것 |
|---|---|
| 아바타 | `.vavatar`, `.vrm`(0.x와 1.0), `.warudo`, `.vsfavatar`, `.meligo` |
| 아바타의 기능 | 표정 메뉴, 애니메이터, PhysBone, 얼굴 추적 표정 |
| 장비 | 웹캠, 마이크, iPhone, VMC, SteamVR, Ultraleap, 게임 컨트롤러(손에 들기는 {pro}), VR 헤드셋 얼굴 추적(실험적) |

`.warudo`, `.vsfavatar`, `.meligo` 파일과 VRM 0.x의 특수한 셰이더는 원래 앱과 다르게 보일 수 있습니다. 앱에 실험적이라고 적힌 기능은 장비와 환경에 따라 결과가 다를 수 있습니다.
