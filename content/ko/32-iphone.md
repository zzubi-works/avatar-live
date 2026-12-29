---
where: 장치 › 트래킹 소스
icon: Input
keywords: 아이폰 아이패드 페이스 아이디 iFacialMocap FaceMotion3D ARKit 퍼펙트 싱크 VTube Studio MeowFace 안드로이드
related: 30-webcam, 35-tune-face, 31-microphone
---
# iPhone으로 얼굴 움직이기

iPhone의 앞 카메라로 표정을 더 섬세하게 읽습니다. 얼굴은 iPhone, 손은 웹캠으로 함께 쓸 수 있습니다.

## 연결하기 {#connect}

iPhone에 iFacialMocap이나 FaceMotion3D 앱이 있어야 합니다. Avatar Live와 다른 회사의 앱입니다.

1. iPhone과 PC를 같은 Wi-Fi에 연결합니다.
2. 핫바에서 {icon:Input} 장치를 열고 「트래킹 소스」를 펼칩니다.
3. 「얼굴 엔진」에서 쓰는 앱을 고릅니다.

    ![얼굴 엔진에서 iPhone 앱 고르기](img/g-054.png#3x4)

4. 바로 아래에 나온 이 PC의 주소를 iPhone 앱의 보낼 주소 칸에 넣습니다.
5. 「연결 테스트」를 누릅니다.
6. 얼굴이 움직이기 시작하면 3초쯤 정면을 봅니다. 저절로 맞춰집니다. 어긋나면 「정면 보정」을 누릅니다.

「끊기면 웹캠으로 대체」를 켜 두면 iPhone 연결이 끊긴 동안 웹캠이 얼굴을 대신 움직입니다.

## VTube Studio나 MeowFace 쓰기 {#vtube-studio}

1. 「장치」 창에서 「외부 트래킹」을 펼치고 「VTube Studio / MeowFace」를 켭니다.
2. 휴대폰 앱에 나오는 주소를 「휴대폰 IP」에 넣습니다.
3. 정면을 보고 「머리 중앙 맞추기」를 누릅니다.

## 잘 안될 때 {#trouble}

- 휴대폰에는 연결됨인데 움직이지 않습니다: 「방화벽에서 허용」이 보이면 누릅니다. Windows가 물으면 「예」를 누르세요.
- 「iPhone을 기다리는 중…」이 계속 나옵니다: 두 기기가 같은 Wi-Fi에 있는지, 휴대폰에 넣은 주소가 맞는지 봅니다.
- 포트를 쓰고 있다고 나옵니다: 같은 앱을 받는 다른 프로그램을 끕니다.
- 좌우나 위아래가 반대입니다: 「고급」에서 그 방향의 반전을 켭니다.
