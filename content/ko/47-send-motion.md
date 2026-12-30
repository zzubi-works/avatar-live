---
where: 출력 › 움직임만 보내기
icon: Output
keywords: VRChat OSC VMC 셀카 표현 표정 페이셜 VRCFT
related: 34-vr-face, 33-trackers, 09-output
---
# VRChat과 다른 앱으로 움직임 보내기

화면 대신 움직임만 보냅니다. 웹캠으로 얼굴 추적용 VRChat 아바타의 표정을 움직일 수 있습니다.

## VRChat 아바타 움직이기 {#osc}

1. VRChat에서 액션 메뉴를 열고 Options → OSC → Enabled를 켭니다.
2. Avatar Live의 핫바에서 {icon:Output} 출력을 열고, 아래쪽 「움직임만 보내기」에서 「VRChat OSC」의 스위치를 켭니다.
3. 「VRChat OSC」를 눌러 펼치고 「VRCFaceTracking (FT/v2)」를 켭니다. 「얼굴 표정」도 켜 둡니다.

    ![움직임만 보내기](img/g-110.png#3x4)

| 항목 | 켜면 |
|---|---|
| 「VRChat 셀카 표현과 함께 사용」 | VRChat의 셀카 표현과 겹치지 않게 팔은 보내지 않습니다. |
| 「상체·고개·골반 전송」 | 상체, 고개, 골반의 움직임을 보냅니다. 이 값을 받는 설정이 들어 있는 아바타만 움직입니다. |
| 「얼굴 표정」 | 표정을 보냅니다. |
| 「VRCFaceTracking (FT/v2)」 | 얼굴 추적용으로 만든 아바타의 표정을 움직입니다. Avatar Live에도 같은 아바타를 불러와야 합니다. |
| 「빠른 갱신 (60 Hz)」 | 더 부드럽게 보냅니다. |

주소 `127.0.0.1`과 포트 `9000`은 그대로 두면 됩니다. VRChat이 다른 PC에 있을 때만 그 PC의 주소로 바꾸세요.

## 다른 앱으로 보내기 {#vmc}

VMC를 받는 앱이라면 「VMC 출력」의 스위치를 켜고, 이름을 눌러 펼친 뒤 받는 앱에 적힌 「포트」를 넣습니다. 처음 값은 `39540`입니다. 표정도 보내려면 「쉐이프키」를 켜 두세요.

## 잘 안될 때 {#trouble}

- VRChat이 포트를 쓴다고 나옵니다: Avatar Live의 「OSC 입력」을 끄거나 그 포트를 `9002`로 바꿉니다.
- 아바타가 안 움직입니다: VRChat에서 OSC가, Avatar Live에서 「VRCFaceTracking (FT/v2)」가 켜져 있는지, 그 아바타에 얼굴 추적이 들어 있는지 봅니다.
- 「자신에게 전송하지 않도록 다른 포트를 고르세요.」: 받는 포트와 보내는 포트를 다르게 넣습니다.
