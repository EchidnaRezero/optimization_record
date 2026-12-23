# 커스텀 노드·입력 준비

| 그래프 | 처음에 필요한 확장 | 준비할 입력 |
|---|---|---|
| Anima 01, MOSS 공식, Krea 2 01, Qwen 공식 | 최신 ComfyUI 기본 노드와 공식 템플릿. 누락 노드가 보이면 ComfyUI·프런트엔드부터 업데이트 | T2I는 프롬프트, 편집은 앞 단계 이미지. 원본 입력 이름은 예시라 본인 파일로 교체. |
| Anima 02 SnapRef | [ArcAnima/SnapRef](https://github.com/ArcAnima/SnapRef), 기본 LoRA 로더가 아닌 SnapRef 노드 | 캐릭터 한 장. 파일명 `reference.png`를 맞추거나 드롭다운에서 재선택. |
| Anima 03 Pose | [kohya-ss/ComfyUI-Anima-LLLite](https://github.com/kohya-ss/ComfyUI-Anima-LLLite), `AnimaLLLiteApply_sdscripts` | [toyxyz RGB 포즈 예제](https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/resolve/main/example_workflow/3dpose_example.png). |
| Anima 04 Pose+Regions | LLLite + [toyxyz test nodes](https://github.com/toyxyz/ComfyUI_toyxyz_test_nodes). 원본 [작성자 설치 설명](https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/blob/main/example_workflow/README.md)을 우선 확인 | 3D 인형·지역 편집기 예제 상태 내장. pose+regional이며 SnapRef를 함께 연결한 그래프는 아닙니다. |
| Krea 2 02 | [lbouaraba Krea2Edit](https://github.com/lbouaraba/comfyui-krea2edit) | 본인 이미지 1장. 보조 사람 참조 그룹은 처음에 bypass. |
| Krea 2 03 | [CliffNodes Regional MultiLoRA](https://github.com/CliffNodes/Krea2-Multi-Character-Lora-Node-with-bounding-box-Scene-and-Outfit-Edit) + [KJNodes](https://github.com/kijai/ComfyUI-KJNodes)(박스 작성 노드) | 본인 장면/의상으로 `LoadImage` 교체 또는 해당 참조를 끄고 연결 해제, 두 인물 LoRA의 자리표시자 선택 교체. |
| LTX 2.5 | 01~03은 공식 Comfy 템플릿. 고급 템플릿은 [Lightricks ComfyUI-LTXVideo 2.5](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/2.5/README.md)가 정한 버전과 노드 경로를 따름 | T2V는 프롬프트, I2V/FLF2V는 1/2장, Motion Track은 그린 제어 경로, Ingredients는 구성 시트. |
| MiniMax H3 Native | ComfyUI 기본 H3 노드와 [comfyui_weights_ref.md](comfyui_weights_ref.md) ([comfyui_weights.tsv](comfyui_weights.tsv)) | 첫·끝 프레임은 두 LoadImage 입력에 각각 연결하고, 다중 참조는 템플릿의 영상·이미지·음향 슬롯을 사용합니다. |

**Civitai 출처가 필요한 경우:** [SnapRef v2a 카드](https://civitai.com/models/3028191/snapref?modelVersionId=3457619) · [Krea 2 Regional MultiLoRA](https://civarchive.com/models/2758211?modelVersionId=3183348). 실제로 동봉한 일부 그래프는 동일 제작자 GitHub/HF 또는 작성자 공개 JSON에서 받았습니다. 실제 각 파일의 URL은 목록 참조.
