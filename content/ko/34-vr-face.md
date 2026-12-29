---
where: 장치 › 트래킹 소스
icon: Input
keywords: VRCFT VRCFaceTracking 퀘스트 프로 바이브 페이셜 트래커 헤드셋 표정
related: 33-trackers, 47-send-motion, 35-tune-face
---
# VR 헤드셋으로 얼굴 움직이기

얼굴 추적이 되는 VR 헤드셋으로 표정을 움직입니다. VR 게임을 방송할 때 씁니다. 아직 실험적인 기능입니다.

## 연결하기 {#connect}

VRCFaceTracking이 필요합니다. 다른 곳에서 만든 무료 프로그램이며 Steam에서 받을 수 있습니다.

1. VRChat을 끕니다. 켜져 있으면 VRChat이 얼굴을 가져갑니다.
2. VRCFaceTracking을 켜고, 내 헤드셋용 모듈이 있는지 봅니다.
3. 핫바에서 {icon:Input} 장치를 열고 「트래킹 소스」의 「얼굴 엔진」에서 「VRCFT」를 고릅니다. 옆에 「VR 헤드셋 (실험적)」이라고 적혀 있습니다.

    ![얼굴 엔진에서 VRCFT 고르기](img/g-058.png#3x4)

4. 머리와 손은 [SteamVR](33-trackers.md#steamvr)로 고릅니다.
5. 정면을 보고 「정면 보정」을 누릅니다.

## 잘 안될 때 {#trouble}

- VRChat을 껐는데도 안 들어옵니다: VRCFaceTracking을 껐다가 다시 켭니다.
- 포트 9000을 쓰고 있다고 나옵니다: Avatar Live의 「OSC 입력」을 끄거나 그 포트를 바꿉니다.
- 얼굴이 없다고 나옵니다: VRCFaceTracking에서 헤드셋이 연결되어 있는지 봅니다.
