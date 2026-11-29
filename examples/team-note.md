# Example team conversation

A fictional note captured by the feature owner. The quoted conversation is the input to the exercise.

> **서윤 · QA** — 검색 서버가 실패했는데도 “검색 결과가 없어요”로 보여요. 검색에 성공해서 진짜 결과가 0건인 경우하고 구분할 수 있을까요?
>
> **민재 · 검색 담당** — 이번에는 세 가지만 맞추죠. HTTP 200에 결과가 있으면 목록, 200에 빈 목록이면 빈 상태, 500에 빈 목록이면 오류 상태예요.
>
> **하린 · 디자인** — 세 상태는 기존 목록·빈 상태·오류 화면을 그대로 씁시다. 다시 시도 버튼은 다음에 결정해요.
>
> **서윤 · QA** — 좋아요. 0건과 서버 실패를 각각 재현해 볼게요.
>
> **민재 · 검색 담당** — 제가 이슈를 쓰고 구현할게요. 상태 선택은 제가 맡고, 공통 오류 화면의 디자인을 바꿔야 한다면 하린과 따로 합의할게요.

Read the [owner's issue](issue.md) to see which parts become acceptance criteria and which stay open.
