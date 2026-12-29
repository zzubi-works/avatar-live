---
icon: Menu
keywords: 익스포터 유니티 Unity VCC ALCOM vavatar 변환 내보내기 VRChat Modular Avatar 모듈러
related: 03-launcher-and-library, 24-outfits-and-colors, 12-troubleshooting
---
# 아바타 파일 만들기

Unity에 있는 VRChat 아바타를 Avatar Live에서 여는 파일로 만듭니다. 의상, 표정 메뉴, 흔들림이 그대로 담깁니다.

`.vavatar`나 `.vrm` 파일이 이미 있다면 이 쪽은 건너뛰고 [바로 여세요](03-launcher-and-library.md#open).

## 익스포터 설치하기 {#install}

1. 아래 단추를 눌러 VCC나 ALCOM에 저장소를 더합니다.

    [VCC · ALCOM에 저장소 추가](vcc://vpm/addRepo?url=https%3A%2F%2Fraw.githubusercontent.com%2Fzzubi-works%2Favatar-exporter%2Fmain%2Findex.json){button}

2. 아바타 프로젝트의 패키지 목록에서 Curious Bobby - Avatar Exporter를 더합니다.
3. Unity에서 그 프로젝트를 엽니다.

단추로 열리지 않으면 아래 주소를 복사해 VCC의 Settings → Packages → Add Repository에 넣으세요.

```text
https://raw.githubusercontent.com/zzubi-works/avatar-exporter/main/index.json
```

`.unitypackage`로 받았다면 Unity의 Assets → Import Package → Custom Package…로 넣습니다.

## 파일로 만들기 {#export}

1. 아바타가 있는 장면을 엽니다.
2. Unity 위쪽 메뉴에서 Curious Bobby → Avatar Exporter를 누릅니다.

    ![Unity의 아바타 익스포터](img/g-022.png#3x4)

3. 아바타 칸에 내 아바타가 있는지 봅니다. 비어 있으면 아바타 찾기를 누르거나 Hierarchy에서 끌어 넣습니다.
4. Avatar Live에 표시할 이름과 저장 폴더를 정합니다.
5. .vavatar 내보내기를 누릅니다.
6. 끝나면 파일 보기를 눌러 만든 파일을 확인합니다.
7. Avatar Live에서 그 파일을 [엽니다](03-launcher-and-library.md#open).

VRChat에 올릴 때처럼 Modular Avatar나 VRCFury가 함께 처리됩니다. 따로 합쳐 둘 필요가 없습니다. 메뉴에 없는 표정도 쓰고 싶으면 표정 클립 (선택)을 펼쳐 더하세요.

## 아바타를 고쳤을 때 {#again}

Unity에서 옷이나 머리를 바꾼 뒤 같은 방법으로 다시 내보내고, Avatar Live에서 새 파일을 엽니다. 앱에서 해 둔 설정은 남길 수 있습니다.

> 💡 {icon:Settings} 설정의 「설정 파일」에서 「내보낸 파일 자동 반영」을 켜 두면, 다시 만들 때마다 앱의 아바타가 저절로 바뀝니다.

## 소품 파일 만들기 {#props}

모자, 컵, 의자 같은 물건도 Unity에서 `.vprop` 파일로 만들어 [방에 놓거나 아바타에 붙일](63-objects.md#add) 수 있습니다.

1. Unity 위쪽 메뉴에서 Curious Bobby → Prop Exporter를 누릅니다.
2. 오브젝트 또는 프리팹 칸에 물건을 끌어 넣습니다.
3. 파일 이름과 저장 폴더를 정하고 .vprop 내보내기를 누릅니다.

## 잘 안될 때 {#trouble}

- 내보내기 단추가 눌리지 않습니다: 재생 모드를 끄고, Unity가 스크립트를 다 읽을 때까지 기다립니다. 콘솔에 빨간 오류가 있으면 먼저 고칩니다.
- 일부가 분홍색입니다: 그 부분의 재질이 Unity에서 정상으로 보이는지 확인하고 다시 내보냅니다.
- 옷이나 장식이 안 나옵니다: Unity에서 꺼져 있지 않은지 봅니다.
- 원인을 모르겠습니다: 익스포터의 진단 보내기를 누르면 개발자가 살펴볼 수 있습니다. 아바타 파일이 암호화되어 함께 전송됩니다.

아바타와 의상을 방송에 써도 되는지는 만든 사람의 규약을 따릅니다. [아바타와 소품](13-license.md#avatars)도 확인하세요.
