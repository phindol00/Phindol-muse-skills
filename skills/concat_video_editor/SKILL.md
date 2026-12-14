# Concat 영상 편집기 연동·대체 편집

Concat은 jub0t/Concat (AGPL-3.0, https://github.com/jub0t/Concat)이다. 코드베이스 컨텍스트 도구가 아니라 CapCut 대안 오픈소스 영상 편집기이며 자동 자막과 배경 제거와 음성 복제와 키프레임과 4K 내보내기를 로컬에서 수행하고 MCP 서버를 내장한다.

## 이 환경에서의 위치

- 이 Muse VM에는 Concat 바이너리와 Rust 빌드 도구가 없어 앱 자체는 설치하지 않았다. 소스 빌드는 Rust 1.93 이상과 FFmpeg 7 이상 개발 라이브러리와 C++ 컴파일러가 필요하고 GUI 앱이라 VM에서 돌릴 실익이 없다.

- 사용자가 자기 Mac에 Concat을 설치하면 그 앱의 MCP 서버를 에이전트가 쓸 수 있다. macOS 실행 파일 경로는 /Applications/Concat.app/Contents/MacOS/concat 이고 인자는 --mcp 이다.

- 연동 전에는 python3 ~/workspace/custom-skills/concat_video_editor/scripts/check_concat.py 로 현재 환경에 Concat과 ffmpeg가 있는지 먼저 확인한다.

## Concat이 있을 때

- MCP 도구로 프로젝트 생성과 미디어 가져오기와 자르기와 자막과 키프레임과 효과와 미리보기 프레임과 내보내기를 수행한다. 편집은 project_save 전까지 메모리에만 있다.

- 창이 열려 있고 설정의 Automation이 켜져 있으면 창 경유 모드를 쓴다. 화면에 열린 프로젝트를 덮어쓰지 않는 안전한 경로이다.

- 자동화 토큰이 담긴 automation.json과 CONCAT_API_TOKEN 값은 읽어 보여주거나 공유하지 않는다. API 서버는 암호화되지 않으므로 127.0.0.1 밖으로 노출하지 않는다.

- 음성 복제는 본인 동의가 있는 목소리에만 쓴다.

- Concat 코드나 모델을 복사해 배포할 때는 AGPL-3.0 조건을 따른다. 이 스킬은 코드가 아니라 사용법만 담았다.

## Concat이 없을 때의 대체 편집

- 자르기와 이어붙이기와 화면비 변환과 자막 입히기와 썸네일 추출 같은 작업은 이 환경의 ffmpeg로 바로 수행한다. 사용자에게 앱 설치를 먼저 요구하지 않는다.

- 자동 자막이 필요하면 transcribe_recordings 스킬로 전사한 뒤 ffmpeg로 자막을 입힌다.

- 타임라인 GUI에서 직접 만져야 하는 작업만 Concat 설치를 안내한다. 공식 배포처는 concatapp.com과 GitHub Releases뿐이며 유료이거나 광고가 붙은 복사본은 공식이 아니다.

- macOS에서 서명되지 않은 빌드가 막히면 원본 README의 quarantine 해제 명령을 안내하되 실행은 사용자가 직접 하게 한다.

## 검증

- 편집 결과는 ffprobe로 길이와 해상도와 코덱을 확인하고 프레임을 뽑아 눈으로 본 뒤 전달한다.

- Concat MCP로 작업했으면 export_status로 완료를 확인한 뒤 결과 파일을 확인한다. 시작만 하고 완료로 보고하지 않는다.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/hatch/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- 단순 편집은 ffmpeg가 빠르고 재현 가능하다. Concat은 자막 스타일과 키프레임과 효과를 눈으로 보며 조정할 때 가치가 있다.
