# ComfyUI 표준 비교 프롬프트 (비정량 결과물 · 태스크 기준)

비정량 품질 대조 및 태스크 기준(Sanity Band) 확인을 위해 복사해 쓰는 표준 입력입니다.

## 2D

- **Anima 01:** `masterpiece, best quality, score_7, safe, solo, adult woman, silver hair, short bob, red scarf, blue raincoat, holding an umbrella, full body, rainy city street, night, clean lineart, cel shading`
- **Anima 02:** 01 이미지를 참조에 넣고 SnapRef를 `char`로 전환. `adult woman, beige coat, indoors, holding a coffee cup, seated at a window, warm watercolor wash`. 유지할 것: 얼굴과 머리. 바꿀 것: 코트·자세·화풍.
- **Anima 03:** [RGB 3D 포즈 예제](https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/resolve/main/example_workflow/3dpose_example.png) 또는 동일 형식 자체 입력을 `LoadImage`에서 교체. 새 포즈를 따르는지만 먼저 확인.
- **Anima 04:** 원본 JSON에 pose/region 에디터 상태를 포함. 왼쪽 인물은 빨간 스카프, 오른쪽은 노란 모자. 처음에는 박스가 크게 겹치지 않게 두고, 색이 서로 넘어가는지 기록.
- **MOSS 01/02:** `A cel-shaded travel poster. A red tram in the lower half, blue-gray skyline. Put the exact title “RAINY CITY” in the top box.` → 02에선 트램 박스와 제목 박스 두 개. 레이아웃이 사라지면 prompt enhancer를 끄고 JSON이 그대로 들어가는지 확인.
- **MOSS 03/04:** `Change only the scarf from red to blue. Preserve the face and background.` → 04에선 이 사진이나 별도 기준 장면을 넣고 색/깊이를 함께 사용.
- **LTX:** `A hand-painted 2D animation shot with clean outlines and flat cel shading. An adult courier in a blue coat opens a red umbrella and takes two steps to the left. Static camera. Soft rain sound.` → I2V에는 Anima/MOSS 결과, FLF2V에는 시작·끝 2장. Motion Track은 길이 짧은 이동 경로 한 개, Ingredients는 한 장의 정리된 인물·소품 시트.

## 실사

- **Krea/MOSS/Qwen 01:** `Documentary photograph of an adult courier wearing a blue raincoat and a red scarf beside a tram stop, overcast light, wet pavement, eye-level 50 mm, candid expression, natural skin texture.`
- **편집 02:** `Change only the red scarf to dark green. Preserve the exact face, pose, coat, framing, and background.` 원본과 같은 배경·얼굴인지 먼저 평가. 둘째 입력은 장면 합성이 필요해진 뒤에만.
- **실사 MOSS 03/04:** 카페 테이블 아래에는 빨간 컵, 위쪽에는 전광판 문구 `LAST TRAIN`. 박스 템플릿과 색/깊이 템플릿을 각각 비교.
- **Krea 2 Regional:** 첫 실행은 신규 소재 없이 인물 LoRA 두 개와 서로 겹치지 않는 두 박스만. [weights_ref.md](weights_ref.md)의 예시를 쓸 경우 각각 **Natacha**(`natacha_lds`), **Liara**(`Liara T'Soni`) 트리거와 역할을 지역 프롬프트에 적고, 전역 프롬프트에는 조명·장소·상호작용만. 의상/배경 참조를 연결할 때 샘플 `LoadImage`를 본인 파일로 교체.
- **LTX / MiniMax 영상:** `A single real-world cinematic shot. An adult courier steps off the tram, closes a wet umbrella, and turns left. Eye-level locked camera, natural motion, a brief door chime and soft rain.` → 5초 안팎의 한 컷부터. FLF2V에는 양 끝, R2V에는 역할이 다른 참조만, 음향은 가능하면 독립 트랙.

**같은 광원·동작을 H3 2D로 비교:** `02-Photo/MiniMax-H3-Native`의 영상 워크플로에 위 2D LTX 프롬프트를 입력하세요.
