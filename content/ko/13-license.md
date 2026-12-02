# 에디션과 라이선스

Avatar Live의 사용권, 외부 프로그램의 사용권, 아바타·소품의 사용권은 각각 다릅니다.

## 에디션

| 항목 | Basic | Pro |
|---|---|---|
| 이용 범위 | 개인적·비공개 사용 | 방송·영상 공개·상업적 이용 |
| 가격 | 1,990엔 | 3,980엔 |
| 추적·아바타 메뉴·바람/중력 (PhysBone) | 지원 | 지원 |
| OBS·가상 카메라·VRChat OSC·Stream Deck·MCP | 지원 | 지원 |
| 기본 화면 효과 | 지원 | 지원 |
| 사진 저장 · 방송 화면 캡처 | 최대 1080p | 최대 8K |
| 최대 출력 | 1080p | 4K |
| 워터마크 | 있음 | 없음 |
| 손에 드는 자세 (9종 컨트롤러) | — | 지원 |
| 포징·포즈 라이브러리·모션 시퀀서·모션 재생기 | — | 지원 |
| 소품·추가 공유 소스 (이미지·텍스트 포함) | — | 지원 |
| 여러 아바타·스튜디오 카메라 | — | 지원 |
| 원격 세션·MP4 녹화·공유 화면 캡처 | — | 지원 |
| 추가 화면 효과 | — | 지원 |
| 방송 연동·간편 설정 (베타) | — | 지원 |
| 노드 편집기 (베타) | 보기만 | 지원 |
| 기본 내장 방·내 방 (FBX)·방 편집 | — | 지원 |
| DLC 방 팩 | 별도 구매 | 별도 구매 |

가격과 판매 조건은 BOOTH 상품 페이지의 표시를 따릅니다.

OBS·카메라 출력에는 Spout2·NDI·가상 카메라가 포함됩니다. 기본 화면 효과는 포스트 프로세싱, 추가 화면 효과는 후처리 효과와 환경 광 차폐입니다. MCP는 Basic에서도 연결할 수 있지만 Pro 전용 기능(노드 편집·Pro 조명 등)은 Pro에서 사용할 수 있습니다.

## 활성화와 업그레이드

- 라이선스 1개는 1명이 1대의 PC에서 사용합니다.
- 활성화와 라이선스 확인에는 인터넷 연결이 필요합니다.
- 다른 PC로 직접 옮기기는 1회 가능합니다. 이후 이전은 문의를 통해 검토합니다.
- Basic → Pro: 업그레이드를 구매한 뒤 설정 → 라이선스 → 다른 코드 입력에 넣습니다.
- 체험 중 구매: 설정 → 라이선스 → 다른 코드 입력에 라이선스를 넣습니다.
- DLC 방 팩: BOOTH 주문번호를 같은 다른 코드 입력에 넣습니다. 라이선스는 그대로이고, 그 PC에서 방 팩을 받을 수 있게 됩니다. 다른 PC로 옮기기는 1회 가능합니다.

프로그램·라이선스 코드의 재배포·대여·공유·수정이나 보호 수단 우회는 허용되지 않습니다. 자세한 내용은 [이용약관](legal-terms.md)을 따릅니다.

## NDI

NDI®는 Vizrt NDI AB의 등록 상표입니다. [NDI 공식 사이트](https://ndi.video/)

네트워크 영상 전달에 사용하는 외부 기술입니다.

- Avatar Live에 포함된 NDI Runtime은 NDI SDK 라이선스를 따릅니다.
- 라이선스 전문은 프로그램의 `AvatarLive_Data/Plugins/x86_64/Processing.NDI.Lib.Licenses.txt`에 있습니다.
- [NDI Tools](https://ndi.video/tools/)는 별도로 받는 프로그램입니다. Avatar Live에 포함되지 않습니다.
- OBS에서 받는 [DistroAV](https://github.com/DistroAV/DistroAV)는 별도 프로젝트이며 해당 프로젝트의 라이선스를 따릅니다.

[NDI SDK 이용 조건](https://docs.ndi.video/all/developing-with-ndi/sdk/licensing) · [NDI 연결 방법](09-output.md#ndi)

## Spout2

같은 Windows PC에서 프로그램끼리 영상을 전달하는 외부 기술입니다.

- Avatar Live의 Spout2 연동에 사용한 [KlakSpout](https://github.com/keijiro/KlakSpout)은 Unlicense를 따릅니다. 배포본의 서드파티 고지에서 전문을 확인할 수 있습니다.
- [OBS Spout2 Capture 플러그인](https://github.com/Off-World-Live/obs-spout2-plugin)은 별도 설치 프로그램이며 해당 프로젝트의 GPL v2 조건을 따릅니다.
- Avatar Live 구매가 OBS 플러그인의 저작권이나 별도 권리를 이전하지는 않습니다.

[Spout2 연결 방법](09-output.md#spout2)

## VB-CABLE

[VB-Audio Software](https://vb-audio.com/Cable/)가 제작한 별도의 가상 오디오 드라이버입니다.

- VB-CABLE은 Donationware이며 사용·배포·라이선스 조건은 VB-Audio가 정합니다.
- 설치 버튼은 VB-Audio의 원본 드라이버를 설치하는 경로입니다. Avatar Live가 개발한 드라이버는 아닙니다.
- 필요한 라이선스와 후원은 [VB-Audio 공식 라이선스 안내](https://vb-audio.com/Services/licensing.htm)를 확인하세요.
- Avatar Live의 구매·Pro 업그레이드가 VB-CABLE의 별도 라이선스를 대신 부여하지 않습니다.

## 아바타와 소품

아바타·의상·텍스처·셰이더·포즈·3D 소품 등 콘텐츠의 권리는 각 원제작자에게 있습니다.

방송에 사용할 때에는 아래 사항과 각 원제작자의 이용 규약을 확인하고 사용하시기 바랍니다.

| 고려할 사항 | 확인할 규약 |
|---|---|
| 방송·영상 공개 | 원제작자가 방송·상업적 사용을 허용하는지 확인합니다. |
| 파일 수정·변환 | 원제작자의 개조·변환 조건을 확인합니다. |
| 원격 세션 전송 | 다른 PC로 데이터 전송과 임시 저장이 허용되는지 확인합니다. |
| 다른 사람에게 제공 | 재배포 또는 제3자 제공 허락을 확인합니다. |

아바타와 소품을 사용하기 전에 각 원제작자의 권리와 이용 규약을 확인하세요. 필요한 이용 허락을 받고 규약을 지킬 책임은 이용자에게 있습니다.

Avatar Live의 구매나 기능 사용은 콘텐츠의 이용 허락을 대신하지 않습니다. Avatar Live 및 개발사는 이용자의 콘텐츠 사용·수정·전송·배포로 발생하는 권리 침해나 분쟁에 책임을 지지 않습니다.

## NiloToon 호환 셰이더 (MIT 오픈소스 기반 독자 구현)

Avatar Live는 유료 상용 NiloToon Pro를 포함하거나 재배포하지 않습니다. 별도 유료 셰이더 라이선스 없이 URP 환경에서 NiloToon 계열 아바타를 렌더링할 수 있도록, MIT 라이선스로 공개된 [UnityURPToonLitShaderExample](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample) 오픈소스 예제를 기반으로 독자 포크·구현한 호환 셰이더를 제공합니다.

- 공식 유료 NiloToon Pro 및 원본 앱과 일부 렌더링 표현·특수 파라미터·기능 차이가 있을 수 있으며, 원작자와 공식 제휴·승인 관계가 아닙니다.
- 향후 자체 오리지널 셰이더 **BobbyToon**으로 대체·전환할 예정입니다.
- `.meligo`, `.vsfavatar`, `.warudo`, `.vrm`, `.glb`/`.gltf` 포맷 및 PotaToon 호환 기능은 상호운용성을 위한 독립 구현이며, 모든 상표 및 제품명의 권리는 각 소유자에게 있습니다. 일부 셰이더·물리·컴포넌트 동작은 원본 앱과 다를 수 있습니다.
- 원저작 표시: `Copyright (c) 2020 ColinLeung-NiloCat` (MIT License). 라이선스 전문은 앱 배포본의 `THIRD_PARTY_NOTICES.md`에서 확인할 수 있습니다.

## Lua

Avatar Live의 스크립트 기능에 쓰는 [Lua](https://www.lua.org/) 5.4.9가 배포본의 `AvatarLiveLua.dll`에 들어 있습니다. Lua는 MIT 라이선스를 따릅니다.

```text
Copyright (C) 1994-2026 Lua.org, PUC-Rio.

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

## 오픈소스와 독립성

포함된 오픈소스 구성 요소는 각각의 라이선스를 따릅니다. 프로그램과 Exporter에 동봉된 고지를 확인하세요.

Avatar Live와 Avatar Exporter는 Curious Bobby Co.의 독립 제품입니다. VRChat SDK·NDMF·Modular Avatar·VRCFury를 배포하지 않으며, 각 개발사의 공식 제품이나 승인 제품이 아닙니다. VRChat 계정과 서버에 접속하지 않습니다.

## 실험적 기능

앱에서 실험적으로 표시된 기능은 장치와 환경에 따라 동작이 다를 수 있습니다. 구매 전 필요한 장치와 [지원 범위](12-troubleshooting.md#지원-범위)를 확인하세요.

## 관련 문서

[이용약관](legal-terms.md) · [개인정보처리방침](legal-privacy.md) · [환불 정책](legal-refund.md) · [판매자 정보](legal-seller.md)
