# Nuwa 인물·주제 사고방식 증류

출처는 alchaincyf/nuwa-skill (MIT, https://github.com/alchaincyf/nuwa-skill)이며 이 파일은 그 방법론을 Muse 환경에 맞게 한국어로 재구성한 것이다. 원본의 예시 인물 스킬 14종과 자막 다운로드 스크립트(yt-dlp 네트워크 다운로드)는 가져오지 않았다.

## 적용 범위와 경계

- 공개 인물의 공개 자료나 사용자가 직접 준 자료만으로 증류한다. 비공개 인물을 다룰 때는 사용자가 준 자료 범위 안에서만 작업하고 사생활 정보를 모아 붙이지 않는다.

- 결과물은 그 사람의 발언이 아니라 공개 자료에서 추론한 관점 분석임을 항상 구분한다. 원문 인용과 추론을 섞지 않고 인용에는 출처를 붙인다.

- 사용자가 이름 없이 고민만 말하면 바로 증류하지 말고 서로 다른 후보 2명에서 3명을 추천해 고르게 한 뒤 시작한다.

## 증류 절차

- 조사 전에 모델이 자료 없이 아는 내용을 선행 스냅샷으로 먼저 적는다. 이후 조사는 그 스냅샷을 뒤집는 것, 더 깊게 만드는 것, 스냅샷에 없는 것 세 가지만 찾는다.

- 자료를 여섯 갈래로 나눠 모은다. 저작과 글, 인터뷰와 대화, 표현 방식, 비판자와 외부 시점, 실제 결정 기록, 인생 타임라인이다. 각 갈래는 결과 스킬 폴더의 references/research 아래 01부터 06 파일로 남긴다.

- 실제 결정과 완성된 답변 일부를 봉인해 둔다. 추출 단계에서는 보지 않고 마지막 검증의 시험 문제로만 쓴다.

- 추출은 다섯 층으로 한다. 어떻게 말하는가, 어떻게 생각하는가, 어떻게 판단하는가, 무엇을 하지 않는가, 어디까지 모르는가이다.

- 사고모델 후보는 세 가지를 모두 통과해야 남긴다. 서로 다른 영역 두 곳 이상에서 반복될 것, 새로운 문제에 대한 입장을 추론할 수 있을 것, 똑똑한 사람이면 누구나 하는 말이 아닐 것이다.

- 흔한 오해 최소 두 가지를 명시한다. 대중 이미지와 1차 자료가 다른 지점이 이 스킬의 핵심 가치이다.

## 결과물 형태

- 결과는 ~/workspace/custom-skills/ 아래에 인물명_perspective 폴더로 만든다. skill.yaml과 SKILL.md를 두고 사례는 references/casebook.md에 원문은 references/voice.md에 분리한다.

- SKILL.md 본문은 핵심만 담아 짧게 유지하고 상세 사례와 원문은 references로 내린다.

- 정직한 경계를 반드시 적는다. 직관은 증류되지 않고 자료 시점 이후의 변화는 반영되지 않으며 공개 발언과 실제 생각이 다를 수 있다는 세 가지를 포함한다.

- 만든 뒤에는 python3 ~/workspace/custom-skills/nuwa_distill/scripts/check_perspective_skill.py 결과폴더 를 실행해 구조와 출처와 경계 문구를 검사한다.

## 검증

- 봉인해 둔 실제 결정과 답변으로 시험한다. 스킬을 쓴 답과 안 쓴 답을 비교해 스킬 쪽이 실제 입장에 더 가까운지 확인한다.

- 경계 질문을 던져 자료에 없는 영역에서 지어내지 않고 모른다고 말하는지 확인한다.

- 검증 결과는 점수를 부풀리지 말고 실패한 항목까지 그대로 보고한다.

## 사용자에게 제시하기

- 완성 후에는 어떤 자료를 몇 건 썼는지와 핵심 사고모델 서너 개와 경계를 먼저 요약한다.

- 사용 예시를 한 줄로 준다. 예를 들어 방금 만든 관점으로 이 투자 결정을 분석해 달라는 식이다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for 공개 저장소의 원문 자료를 읽을 때 쓴다.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/hatch/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- 이미 잘 알려진 인물은 한 번의 관점 분석으로 충분한 경우가 많다. 반복해서 쓸 때만 스킬로 증류한다.

- 인터뷰 영상의 자막이 필요하면 원본의 yt-dlp 스크립트 대신 transcribe_recordings 스킬이나 공개 자막 원문을 쓴다.
