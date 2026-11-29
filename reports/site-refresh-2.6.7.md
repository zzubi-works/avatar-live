# 사이트 갱신 — 2.6.7

v2.2.10 이후 v2.6.7까지 추가·개편된 앱 UI와 기능(손에 드는 자세·9종 컨트롤러, 모션 시퀀서·모션 재생기, PhysBone 바람·중력 및 씬뷰 고르기, 웹캠 공유·60/120fps·고급 트래킹 품질, VRCFT·SteamVR 손가락 정밀 추적·다중 VMC 수신기·방화벽 허용, VRChat OSC 출력, 화면 공유 작업 공간 개편·레이아웃 프리셋·HDR·공유 화면/방송 화면 캡처, 8K 사진, 내 방 FBX·방 하늘·아바타도 비춤, MCP AI 연결, 노드 편집기 별도 창·실시간 동기화·새 노드, Stream Deck, 서랍 너비 조절·값별 초기화 등)을 4개 언어(`ko`, `en`, `ja`, `zh`) 가이드와 홈페이지에 전면 반영했다.

- 기준 앱 저장소: `avatar-live-webcamshare` (`release/2.6.7`, 커밋 `6017298e`, `ProductInfo.AppVersion = "2.6.7"`)
- 기준 웹사이트 저장소: `avatar-live` (`origin/main` `0b42783` 기반, `updates.md` v2.2.10~v2.6.7 포함)
- `updates.md` 기존 패치 노트와 `legal-*.md` 법적 문서는 수정하지 않았으며, 법무·개인정보 검토 필요 항목만 본 보고서 하단에 정리했다.
- **`main`에 push하거나 배포하지 않고 로컬 작업 상태로 유지했다.**

## 감사 및 장별 변경 내역 (v2.2.10 → v2.6.7)

`content/ko/`를 기준(canonical)으로 먼저 정리한 뒤 `en`, `ja`, `zh`를 앱 실제 v2.6.7 4개 언어 문자열표(`Loc*.cs`, `RuntimeDebugPanel.MotionLocalization.cs`)와 동일 구조로 동기화했다.

| 장 | v2.6.7 기준 확인 사항 | 반영한 내용 |
|---|---|---|
| `01-getting-started.md` | VRChat OSC 출력 추가, 서랍 너비 드래그 조절(더블클릭 초기화), 값별 초기화(`↺`), `Alt + 오른쪽 드래그` 끊김 없는 줌, `Ctrl+S` 씬 저장, `Ctrl+F` 설정 검색, 카메라 도구막대의 `바람·중력 (PhysBone)` 및 씬뷰에서 PhysBone 고르기 추가 | 시작 흐름에 VRChat OSC 안내 추가, 패널 서랍 조절·`↺` 초기화·단축키 표 최신화, `바람·중력 (PhysBone)` 하위 절 및 신규 스크린샷(`guide-pb-wind`) 추가 |
| `05-avatar-menu.md` | 아바타 메뉴의 `메시` 카드에 `메시 검색`(메시·셰이프키 동시 검색) 추가, 단축키/Stream Deck 연동 안내 보강 | `메시 · 메시 검색` 절 및 신규 스크린샷(`guide-mesh-search`) 추가, 포즈 내보내기(`.anim`) 및 표정·파라미터 설명 정비 |
| `06-devices.md` | 웹캠 `트래킹 FPS`(30/60/120/자동) 및 `고급`(카메라 해상도·손/몸 갱신 빈도·얼굴 우선), `다른 앱에서도 웹캠 쓰기`(`Avatar Live Webcam`), SteamVR `손가락 정밀 추적(실험적)`, iPhone/VMC `방화벽에서 허용`, `VR 헤드셋 얼굴 추적 (VRCFT)`(실험적, VRChat 동시 사용 불가), `추가 VMC 수신기`(3개 이상, 적용 아바타·우선순위·8채널) | 3개 신규 절·신규 스크린샷(`guide-webcam-advanced`, `guide-vrcft`, `guide-vmc-receivers`) 추가, SteamVR·iPhone·VMC 방화벽 및 다중 수신기 안내 반영 |
| `07-motion.md` | 머리 `움직임 반응`(낮은 지연/균형/부드러움), 추적·포즈 중 호흡/대기 움직임 개선, `혀 · 볼 부풀림` 키 지우기(`×`), Pro 전용 `손에 드는 자세 (9종 컨트롤러)`(게임패드 Xbox/PS, 레이싱 휠 270/540/900°, 아케이드 스틱 레버/레버리스, 비행 스틱·스로틀, 펜 타블렛 평면/액정, 리듬 컨트롤러, 크기·위치·엄지·손/팔꿈치 미세 조정, 앉은 자세 자동 보정) | `움직임 반응`·`×` 키 지우기·호흡 설명 반영, `손에 드는 자세 (Pro)` 절 및 신규 스크린샷(`guide-held-pose`) 추가, 불필요한 "입력한 글자는 기록하지 않습니다" 문구 제거 |
| `08-scene.md` | 포징 `축 방향 이동(W, Ctrl 1cm)`, 포즈 라이브러리 `추적 허용`·`모션 편집`, Pro `모션 시퀀서 & 모션 재생기`(`.anim`/`.vmd` 내보내기, 카메라·조명·소품·방 트랙, 새 모션, 실시간 얼굴·시선 대상), `내 방(FBX)`(`+ 방 추가`, `방으로 쓰기`), `방 하늘`, 방 불빛의 `아바타도 비춤`(기본 켜짐 — 기존 "아바타를 비추지 않음" 오류 수정), `방 분위기`(AO는 방에만 적용), 감독 모드 경량 씬뷰, 조명 `Ctrl+Z/Y`·`↺`·`효과 초기화`, 사진 최대 `8K` 및 `방송 화면 캡처`, `스튜디오 녹화`(`앱 소리`), `방송 화면 녹화`(대기 상태·`공유 화면 캡처` Pro) | 2.2.0 구형 콜아웃 제거, 모션 시퀀서/재생기(`guide-motion-sequencer`)·방송 화면 녹화(`guide-broadcast-record`)·내 방(FBX)·아바타도 비춤·8K·캡처 기능 전면 반영 |
| `09-output.md` | `외부 출력` 카드에 `VRChat OSC`(Basic+Pro) 추가(`VMC 출력`과 함께 배치), 가상 카메라 `‘Avatar Live Camera’로 다시 등록…`, `화면 공유` 작업 공간 개편(그림·글자 소스 Pro, 픽셀 X/Y/W/H·9점 기준점 `정밀 배치`, 소스 잠금/해제, 레이아웃 프리셋, `Avatar Live 소리`, HDR 자동 톤매핑, 디스코드 오디오 장치 진단 및 `소리 설정 열기…`) | `VRChat OSC`(`guide-vrchat-osc`) 및 `소스 편집 작업 공간과 레이아웃 프리셋`(`guide-share-workspace`) 절·스크린샷 추가, `화면 공유`·가상 카메라·오디오 충돌 안내 최신화 |
| `09-broadcast.md` | MCP AI 연출 교차 링크, `간편 설정` 규칙별 켜기/끄기 및 `수정됨` 표시, 디스코드 반응/후원 최대치 `1,000,000`, 던지기·스티커 `궤적 크기`(0.25~3×), 후원 표시 `크기와 글자`, `노드 편집기` 별도 창 열기 및 실행 중 실시간 편집·동기화, 오른쪽 `변수` 탭, `값 복사`/`값 붙여넣기`/`끌어 순서 바꾸기`, 새 노드(소리 재생, 카메라 감독 전환, 씬 오브젝트 값 설정, 아바타 보이기/숨기기, 방송 화면/공유 화면 캡처) | 2.2.0 구형 콜아웃 제거, 노드 편집기 별도 창·변수·새 노드·간편 설정 규칙 스위치·궤적/후원 설정 반영 |
| `10-settings.md` | `단축키` 카드 내 `Stream Deck` 연동(Basic+Pro), `성능` 듀얼 CCD X3D·절약 모드 추적 FPS, `파일 · 정보` 그룹의 `MCP (내 AI 연결)`(Basic+Pro 토글, `127.0.0.1` 로컬 전용, 승인·되돌리기, 3Hz 점멸 안전 제한), `공지`, `설정 검색`(`Ctrl+F`, 스트림덱 등 확장), 서랍 너비 조절 | `Stream Deck`(`guide-streamdeck`) 및 `MCP (내 AI 연결)`(`guide-settings-mcp`) 절·스크린샷 추가, 성능·검색·공지·업데이트 최신화 |
| `12-troubleshooting.md` | `Avatar Live Webcam` 공유, `방화벽에서 허용`, `VRCFT`(VRChat 충돌), 가상 카메라 재등록, 디스코드/화면 공유 가상 오디오 기본 장치 진단, 지원 범위(60/120fps 웹캠, SteamVR, Ultraleap, 9종 컨트롤러 Pro, VRCFT) | 신규 문제 해결 항목 및 최신 지원 범위 표 반영 |
| `13-license.md` | 에디션 표에 `바람/중력 (PhysBone)`, `VRChat OSC · Stream Deck · MCP`, `방송 화면 캡처`, `최대 8K`, `손에 드는 자세 (9종 컨트롤러)`, `모션 시퀀서 · 모션 재생기`, `공유 화면 캡처`, `내 방 (FBX)` 반영 및 MCP Basic/Pro 권한 설명 추가 | 4개 언어 에디션 표 최신화 + 데스크톱 `.edition-table` 열 너비 보정(`assets/site.css`) |
| `home.json` (4개 언어) | 구형 `img:avatar-pop`(v2.2.0 이전 6항목 사이드바·노출 과다) 제거 및 `img:guide-avatar-library`로 교체, `works`에 `Stream Deck` 추가, 9종 컨트롤러·모션 시퀀서·내 방(FBX)·8K·VRCFT·MCP·화면 공유 작업 공간 반영, FAQ 12항목 최신화, `.vrca` 및 키 입력 미기록 등 당연한 면책 문구 제거 | 4개 언어 `home.json` 최신화 (`VRM` 0.x/1.0 직접 불러오기·`.vavatar`·`Unity` 안내 및 `check_guide_parity.py` 조건 유지) |
| `redirects.json` (4개 언어) | 기존 페이지 키·앵커 키 전수 보존, 변경된 대상 헤딩 앵커 동기화 | `HEAD` 대비 모든 리다이렉트 키 100% 유지, 깨진 앵커 0건 |
| `updates.md` / `legal-*.md` | 요청 기준대로 기존 내용 보존 | **수정하지 않음** (`legal-*.md` 검토 필요 항목은 아래 별도 정리) |

### 문구 교정 및 레이아웃 개선

- **당연한 면책 문구 제거**: 사용자 지시에 따라 `home.json`과 가이드 4개 언어 전반에서 `.vrca 파일은 직접 열 수 없습니다`, `입력한 글자는 기록하지 않습니다` 류의 불필요한 문구를 제거하고 `check_guide_parity.py`의 `.vrca` 필수 검사 조건도 함께 정리했다.
- **4개 언어 오역·어색한 표현 일괄 교정**:
  - `en`: `Lit area / Extinguished area`, `lose the trail`, `units received`, `choose who to share it with`, `Softness`, `unsupported shaders`, 인라인 코드/링크 공백 누락 등을 자연스러운 영문과 앱 실제 라벨로 교정.
  - `ja`: `点滅別/点滅同期` → `まばたき（独立）/まばたき（同期）`, `窓` → `ウィンドウ`, `受け取った本数` → `ボーン数`, `共有する相手` → `共有する対象`, `点灯している部分` → `オンの部位`, `腕を下ろして` → `腕をオフにして` 등 교정.
  - `zh`: `窗` → `窗口`, `镜子` → `镜像`, `工作室` → `演播室`, `接收到的本数` → `骨骼数`, `Unity 身份项目` → `Unity 角色项目`, `防止在小声音时打开麦克风` 등 어색한 직역을 자연스러운 간체 중국어와 앱 실제 라벨로 교정.
  - 전체 가이드 `.md`에서 금지된 `**` 굵게 표기 0건 유지.
- **데스크톱 에디션 비교표 넘침 수정 (`assets/site.css`)**: 1440px 데스크톱 렌더링 검수에서 `.prose td:first-child { white-space: nowrap; }` 때문에 `13-license.html`의 `Pro` 열이 오른쪽으로 잘리는 현상을 발견해, `.prose .edition-table`에 고정 열 비율(`46% / 27% / 27%`, 1열 줄바꿈 허용)을 적용해 4개 언어 모두 깔끔하게 표시되도록 고쳤다.

## v2.6.7 UI 스크린샷 재촬영 (4개 언어)

### 촬영 환경 및 안전·개인정보 준수

- **동결 플레이어**: `avatar-live-webcamshare` v2.6.7 소스에서 클린 빌드한 개발 플레이어(`.local/player-2.6.7-real/AvatarLive.exe`, `ProductInfo.AppVersion = "2.6.7"`)만 사용했으며 원본 앱 바이너리와 사용자 실제 프로필(`%LOCALAPPDATA%Low\Curious Bobby Co\Avatar Live`)은 일절 수정하지 않았다.
- **격리 프로필 및 포커스 보호**: 언어별 격리 복사본(`.local/capture/{ko,en,ja,zh}`)에 `AutoUpdate=False`, `InstallOnQuit=False`를 설정하고 `lablock.py run --mode shared` + `focusguard` + 최소화/오프스크린 비활성 창 + 로컬 제어 채널(`-adrControlPort 19465`, `input posted`)로 촬영했다. 촬영 완료 후 촬영 플레이어는 모두 종료했으며 사용자의 기존 실행 프로세스는 건드리지 않았다.
- **아바타·장면·개인정보 정리**:
  - 허용된 아바타 4종(`Main`, `Loop Neko`, `아이리 Straight Flush`, `Kaguya_Mayo_뉴`)만 목록에 남기고 장면 아바타는 `Main`, 스튜디오는 `Main 3` 복사본(`studio-cfc8104191d5` 기반 회색 배경·화면 조명 끔·방/배경 이미지 비움)과 `Main`(`studio-c03f89839740`)을 사용했다.
  - 아바타 메뉴는 일반 표정 하위 메뉴(`eyes star` 타일)만 열어 성인/R18 항목이 노출되지 않게 했다.
  - `Twitch`, `Chzzk`, `Soop`, `Discord`, `Graphs`, `Broadcast`, `DonationBox`, `Share` 설정은 제거하고 언어별 예시 간편 설정 4건, 비활성 예시 그래프 1건, 문서용 IP(`203.0.113.10:47700`), 샘플 추가 VMC 수신기(`VMC 2`, 포트 `39540`, 꺼짐)만 넣었다.
  - 라이브러리 창의 Windows 사용자 경로 줄(v2.6.7 레이아웃 변화에 맞춰 블러 좌표 `y=176..210`으로 보정)과 세션 카드의 내부 IP(`같은 공유기 주소`) 줄을 전 언어 블러 처리했다.
- **촬영 도구 업데이트**: `tools/guide_capture_plan.json`, `tools/capture_guide.py`(`cleanup` 명령 지원), `tools/capture_localized_guides.py`(`focusguard` 호환, `UnityWndClass` 창 선택으로 `UAC_InputIndicatorOverlayWnd` 오탐 해결, 기본 `TwitchRule` 템플릿 내장, `view Upper body` 프레이밍, 신규 12종 촬영 추가)를 갱신했다.

### 신규 추가 스크린샷 (12종 × 4개 언어 = 48장)

| 파일명 | 배치 장 | 내용 |
|---|---|---|
| `guide-pb-wind` | `01-getting-started` | 카메라 도구막대의 `바람·중력 (PhysBone)` 및 `씬뷰에서 PhysBone 고르기` |
| `guide-mesh-search` | `05-avatar-menu` | 아바타 메뉴 `메시` 카드 및 `메시 검색` 입력창 |
| `guide-webcam-advanced` | `06-devices` | `다른 앱에서도 웹캠 쓰기`, `트래킹 FPS`, `고급`(해상도·손/몸 갱신 빈도) |
| `guide-vrcft` | `06-devices` | `트래킹 소스`의 `VRCFT` 얼굴 엔진 설정 |
| `guide-vmc-receivers` | `06-devices` | `추가 VMC 수신기`(이름·포트·로컬 네트워크·적용 아바타·우선순위·채널) |
| `guide-held-pose` | `07-motion` | `손 기본 자세`(Xbox/PlayStation 버튼 배치·위치·크기)와 게임패드를 쥔 `Main` 아바타 |
| `guide-motion-sequencer` | `08-scene` | 모션 시퀀서 전체 작업 화면(아웃라이너·트랙·3D 기즈모·카메라·타임라인) |
| `guide-broadcast-record` | `08-scene` | `스튜디오 녹화`(`마이크 소리`·`앱 소리`)와 `방송 화면 녹화`(`공유 화면 캡처`) |
| `guide-vrchat-osc` | `09-output` | `외부 출력` 카드의 `VRChat OSC` 및 `VMC 출력` |
| `guide-share-workspace` | `09-output` | `공유 레이아웃 편집` 전체 작업 공간(미리보기·소스·오디오 믹서·정밀 배치·레이아웃 프리셋) |
| `guide-streamdeck` | `10-settings` | `단축키` 카드의 `Stream Deck` 토글 및 `플러그인 설치…` |
| `guide-settings-mcp` | `10-settings` | `MCP (내 AI 연결)` 카드(로컬 대기 상태 및 AI 앱별 설정 접기 목록) |

### 기존 재촬영 스크린샷 (91종 × 4개 언어 = 364장)

`guide-auto-expression`, `guide-avatar-library`, `guide-avatar-menu`, `guide-background`, `guide-broadcast-connect`, `guide-camera-aim`, `guide-camera-multiview`, `guide-camera-position`, `guide-camera-toolbar`, `guide-default-pose`, `guide-devices`, `guide-discord`, `guide-donation`, `guide-effects`, `guide-face-adjust`, `guide-face-calibration`, `guide-fall`, `guide-fx-bloom`, `guide-fx-blur`, `guide-fx-chromatic`, `guide-fx-color`, `guide-fx-dirt`, `guide-fx-dof`, `guide-fx-flares`, `guide-fx-hbao`, `guide-fx-night`, `guide-fx-pixelate`, `guide-fx-sharpen`, `guide-fx-vignette`, `guide-gestures`, `guide-hotkeys`, `guide-interaction-test`, `guide-interactions`, `guide-launcher`, `guide-launcher-start`, `guide-light-detail`, `guide-lighting`, `guide-main`, `guide-menu-context`, `guide-menu-poses`, `guide-motion-afk`, `guide-motion-body`, `guide-motion-eyes`, `guide-motion-face`, `guide-motion-hands`, `guide-motion-mouth`, `guide-my-expression`, `guide-ndi`, `guide-node-editor`, `guide-node-editor-lists`, `guide-output-image`, `guide-phone`, `guide-photo-record`, `guide-pose-library`, `guide-pose-tracking`, `guide-posing`, `guide-post-aa`, `guide-post-bloom`, `guide-post-chromatic`, `guide-post-color`, `guide-post-dof`, `guide-post-grain`, `guide-post-motion`, `guide-post-vignette`, `guide-props`, `guide-room`, `guide-rule-light`, `guide-rule-liquid`, `guide-rule-throw`, `guide-rule-trigger`, `guide-scenes`, `guide-session`, `guide-session-options`, `guide-settings-about`, `guide-settings-diagnostics`, `guide-settings-performance`, `guide-settings-ui`, `guide-settings-updates`, `guide-settings-window`, `guide-share`, `guide-simple-setup`, `guide-simple-setup-connect`, `guide-spout`, `guide-steamvr`, `guide-studio-avatar`, `guide-studio-camera`, `guide-tracking-sources`, `guide-twitch`, `guide-virtual-camera`, `guide-vmc`, `guide-websocket`.

- UI 없는 효과 비교샷 `guide-example-*` 10종(언어별)은 기존 검수본을 그대로 유지했다.
- 더 이상 참조되지 않는 옛 WebP 42개(`{ko,en,ja,zh}/{avatar-pop,facecal,launcher,share}[-960].webp` 32개 + `common/{grab[-960],light-*}.webp` 10개)를 `docs/assets/shots/`에서 삭제해 미참조 이미지 0개를 확인했다.

## 빌드 및 검증 결과

| 검사 항목 | 실행 명령 | 결과 |
|---|---|---|
| 사이트 빌드 및 WebP 변환 | `uv run --no-project --with markdown --with pillow python build.py --shots-prefix guide-` | **통과** (`built 64 pages, 455 images`, 참조 WebP 524 / 존재 524 / 미참조 0 / 누락 0) |
| 링크·앵커 검사 (4개 언어) | `python check_links.py ko / en / ja / zh` | **통과** (`ko: 0`, `en: 0`, `ja: 0`, `zh: 0`) |
| 4개 언어 스크린샷·해시 검사 | `python check_site_images.py` | **통과** (`Checked 26 pages x 3 languages; 0 screenshot problems`) |
| 가이드·홈페이지 구조 정합성 | `python check_guide_parity.py` | **통과** (`Checked 10 canonical guide pages x 3 languages and four homepages; 0 mismatches`) |
| 브라우저 렌더링·레이아웃 검사 | `node tools/verify_site.cjs .local/site-review-2.6.7` | **통과** (`4 languages, 64 pages, 3 viewports [1440/900/390], 192 checks, 0 failures`) |
| 시각 검수 | 주요 신규·변경 UI 스크린샷(`ko/en/ja/zh`) 및 `.local/site-review-2.6.7` 데스크톱/모바일 렌더링 직접 열람 | 블러 위치·개인정보 비노출·번역·표 정렬 모두 확인 완료 |

## 사용자 검토 필요 항목

### 1. 개인정보처리방침·이용약관(`legal-privacy.md`, `legal-terms.md`) 검토 후보
법적 문서는 지시에 따라 수정하지 않았다. v2.6.7 소스 기준으로 아래 항목이 현재 `legal-privacy.md` / `legal-terms.md`에 적절히 반영되어 있는지 검토가 필요하다.

1. **v2.6.7 신규 로컬 연동·진단 기능**:
   - **MCP (내 AI 연결)**: 로컬 `127.0.0.1` HTTP 서버와 DPAPI 보호 접속 키를 사용한다. 앱 자체는 외부 전송을 하지 않으나, 사용자가 연결한 제3자 AI 클라이언트(Claude, Codex, Cursor 등)가 읽은 장면·설정 정보를 각 AI 제공사 서버로 전송할 수 있다는 안내와 "다른 앱(JSON)" 복사 시 키 평문 노출 주의 문구 반영 여부.
   - **VRCFT (VR 헤드셋 얼굴 추적)**: OSCQuery mDNS(`224.0.0.251:5353`) 및 로컬 `127.0.0.1` HTTP를 사용하며, 충돌 감지를 위해 실행 중인 `VRChat.exe` 프로세스 여부를 확인한다.
   - **오류 보고(`ErrorReport`) 진단 필드 확장**: 사용자가 자발적으로 보낼 때 포함되는 기술 진단 항목(추적 소스/엔진, MCP 사용 여부, 방송 규칙 진단 요약 등)의 범위 확인.
   - **노드 편집기 별도 창**: 로컬 Named Pipe IPC 통신만 사용(외부 통신 없음).
2. **v2.2.0 이후 기존 외부 통신 엔드포인트 재확인**:
   - `stream-auth.erp.pictures`(방송 OAuth 중계), `discord-check.erp.pictures` 및 Discord CDN 아바타 이미지, `license.erp.pictures`(`/v1/pack/*`, `/v1/notices`, `/v1/feedback`), `avatar-live.zzubi.myds.me/v1/report`(오류 보고), Twitch/치지직/SOOP 공식 API 및 온라인 이미지 스티커 노드의 사용자 지정 URL 요청.

### 2. 스크린샷·콘텐츠 참고 사항
- **`guide-settings-updates`**: 로컬 개발 플레이어 빌드 특성상 버전은 `2.6.7`로 정확히 표시되나 상태 문구가 "이 빌드에는 아직 업데이트 서버가 연결되지 않았습니다"로 표시된다(이전 v2.2.0 촬영본과 동일).
- **`guide-motion-sequencer`**: `Main` 아바타의 사용자 조명 프리셋(`user:7fee108b6ee9`)에 저장된 조명 이름 중 하나가 한국어 `상향등`으로 등록되어 있어 `en/ja/zh` 모션 시퀀서 왼쪽 조명 목록에도 그대로 표시된다(개인정보는 아님).
- **홈페이지 영상 자산**: `assets/video/`의 기존 홍보 영상은 그대로 유지했으며, 텍스트·카드·에디션 비교표·FAQ·아바타 라이브러리 이미지만 v2.6.7 기준으로 최신화했다.
- **배포 전 확인**: 모든 변경은 로컬 작업 트리에만 반영되어 있으며 `main`에 push하지 않았다. 검토 후 커밋·배포하면 된다.
