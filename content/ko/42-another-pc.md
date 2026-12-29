---
where: 출력 › NDI®
icon: Output
keywords: NDI 투컴 두 대 송출컴 네트워크 DistroAV
related: 41-obs, 09-output
---
# 다른 PC로 보내기

방송하는 PC가 따로 있을 때, 집 안 네트워크로 아바타 화면을 보냅니다.

## 연결하기 {#connect}

두 PC가 같은 공유기에 연결되어 있어야 합니다. 받는 PC의 OBS에는 NDI®를 받는 플러그인이 필요합니다.

1. 받는 PC에 [DistroAV](https://github.com/DistroAV/DistroAV/releases)를 설치하고, 그 안내대로 NDI Runtime도 설치합니다. 끝나면 OBS를 다시 켭니다.
2. 아바타가 있는 PC에서 핫바의 {icon:Output} 출력을 열고 「NDI®」의 스위치를 켭니다.

    ![출력 창에서 펼친 NDI®](img/g-099.png#3x4)

3. 방 없이 아바타만 보내려면 창 맨 위의 「배경」에서 「아바타만」을 고릅니다.
4. 받는 PC의 OBS에서 소스 `+` → NDI Source를 넣고, 이름에 Avatar Live가 있는 것을 고릅니다.

OBS 없이 잘 오는지만 보려면 [NDI Tools](https://ndi.video/tools/)의 Studio Monitor를 써도 됩니다.

## 카메라를 따로따로 보내기 {pro} {#per-camera}

{icon:Camera} 카메라 창에서 카메라를 펼치고 「NDI로 따로 보내기」를 켭니다. 세 대까지 됩니다. 「NDI 소스 이름」을 비워 두면 카메라 이름으로 나갑니다.

## 잘 안될 때 {#trouble}

- 이름이 안 보입니다: 두 PC가 같은 공유기에 있는지, 받는 PC의 방화벽이 막고 있지 않은지 봅니다.
- 화면이 끊깁니다: 무선 대신 랜선으로 연결하거나 「화질」에서 해상도를 낮춥니다.

NDI®는 Vizrt NDI AB의 등록 상표입니다. 이용 조건은 [NDI 고지](13-license.md#ndi)에 있습니다.
