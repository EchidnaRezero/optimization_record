# 워크플로 웨이트 다운로드 목록

**웨이트 자체는 ZIP에 없습니다.** 같은 모델 파일명이라면 보통 한 번만 받으세요. 아래 위치는 **Colab ComfyUI 루트** 기준. 파일별로 정확한 전체 경로가 필요한 경우 [weights.tsv](weights.tsv)에서 JSON 이름을 검색하면 됩니다. 워크플로별 원본 URL 및 SHA-256 목록은 [workflows.tsv](workflows.tsv), 샘플 입력 프롬프트는 [prompts_ref.md](prompts_ref.md), 샘플 이미지·커스텀 노드는 [nodes_ref.md](nodes_ref.md)에 별도 수록되어 있습니다.

- **2D/실사에 중복된 MOSS·LTX 그래프는 웨이트를 공유**합니다. Basic LTX INT8와 고급 BF16는 **동일 파일이 아닙니다**. 공식 고급 JSON에 나오는 `ltx-2.3-22b-ic-lora-*` 파일은 Lightricks가 2.5 템플릿에 지정한 어댑터입니다.
- Krea 02는 원본 로더에 `Krea2/` 하위 경로가 저장되어 있고 03은 root 파일명을 선택합니다. 디스크에 한 벌만 두고 **다른 그래프의 드롭다운을 재선택**하면 됩니다.
- Krea Regional 작성자 예제의 `character_A/B.safetensors`는 자리표시자입니다. 모델 카드가 있는 대체 후보 두 개를 넣었으며 본인 Krea 2 호환 LoRA로 교체해도 됩니다.
- LTX Motion Track 내부에 보이는 `ltx-2.3-22b-dev.safetensors`는 선택형 원격 Gemma API의 콤보 값이고 로컬 UNET 로더가 읽지 않습니다. API 옵션을 끄고 로컬 Gemma 경로를 사용하세요.
- MiniMax H3 실사 트랙은 `02-Photo/MiniMax-H3-Native`의 JSON 이름으로 [weights.tsv](weights.tsv)를 검색하세요. 03 첫·끝 프레임은 02 I2V와 같은 웨이트를 사용합니다.

## Anima

| 파일 | 설치 위치 | 단계 | 조건 |
|---|---|---|---|
| [`anima-base-v1.0.safetensors`](https://huggingface.co/circlestone-labs/Anima/resolve/main/split_files/diffusion_models/anima-base-v1.0.safetensors) | `models/diffusion_models/` | 01_T2I, 02_SnapRef, 03_LLLite_Pose, 04_Pose_and_Regions | 기본 |
| [`qwen_3_06b_base.safetensors`](https://huggingface.co/circlestone-labs/Anima/resolve/main/split_files/text_encoders/qwen_3_06b_base.safetensors) | `models/text_encoders/` | 01_T2I, 02_SnapRef, 03_LLLite_Pose, 04_Pose_and_Regions | 기본 |
| [`qwen_image_vae.safetensors`](https://huggingface.co/circlestone-labs/Anima/resolve/main/split_files/vae/qwen_image_vae.safetensors) | `models/vae/` | 01_T2I, 02_SnapRef, 03_LLLite_Pose, 04_Pose_and_Regions | 기본 |
| [`snapref_v2a.safetensors`](https://huggingface.co/0ppxnhximxr/snapref-v2a/resolve/main/snapref_v2a.safetensors) | `models/loras/` | 02_SnapRef | 기본 |
| [`anima_3dpose_6200.safetensors`](https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/resolve/main/anima_3dpose_6200.safetensors) | `models/controlnet/` | 03_LLLite_Pose, 04_Pose_and_Regions | 기본 |
| [`anima_regional_4335.safetensors`](https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/resolve/main/anima_regional_4335.safetensors) | `models/controlnet/` | 04_Pose_and_Regions | 기본 |

## MOSS

| 파일 | 설치 위치 | 단계 | 조건 |
|---|---|---|---|
| [`flux2-vae_small.safetensors`](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/vae/flux2-vae_small.safetensors) | `models/vae/` | 01_T2I, 02_Edit, 02_Layout, 03_Edit, 03_Layout, 04_Color_Depth | 기본 |
| [`moss_image_sft_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/diffusion_models/moss_image_sft_int8_convrot.safetensors) | `models/diffusion_models/` | 01_T2I, 02_Edit, 02_Layout, 03_Edit, 03_Layout, 04_Color_Depth | 기본 |
| [`qwen3.5_9b_w4a8_gptq.safetensors`](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_w4a8_gptq.safetensors) | `models/text_encoders/` | 01_T2I, 02_Edit, 02_Layout, 03_Edit, 03_Layout | 기본 |
| [`moss_image_edit_lora_rank_64_bf16.safetensors`](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/loras/moss_image_edit_lora_rank_64_bf16.safetensors) | `models/loras/` | 02_Edit, 03_Edit | 기본 |
| [`moge_3_vitg_fp16.safetensors`](https://huggingface.co/Comfy-Org/MoGe/resolve/main/geometry_estimation/moge_3_vitg_fp16.safetensors) | `models/geometry_estimation/` | 04_Color_Depth | 기본(깊이/마스크 예측); 제어맵 직접 입력으로 그래프를 바꾸면 생략 |
| [`moss_image_color_depth_control.safetensors`](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/loras/moss_image_color_depth_control.safetensors) | `models/loras/` | 04_Color_Depth | 기본 |
| [`qwen3.5_9b_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_int8_convrot.safetensors) | `models/text_encoders/` | 04_Color_Depth | 기본 |

## LTX25

| 파일 | 설치 위치 | 단계 | 조건 |
|---|---|---|---|
| [`gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/text_encoders/gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors) | `models/text_encoders/` | 01_T2V, 02_I2V, 03_First_Last | 기본 |
| [`gemma4_e2b_it_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/gemma-4/resolve/main/text_encoders/gemma4_e2b_it_int8_convrot.safetensors) | `models/text_encoders/` | 01_T2V, 02_I2V, 03_First_Last | 프롬프트 확장기를 사용할 때; JSON에 기본 연결된 경우 분리해야 생략 가능 |
| [`ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/diffusion_models/ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors) | `models/diffusion_models/` | 01_T2V, 02_I2V, 03_First_Last | 기본 |
| [`ltx-2.5-audio-vae-bf16.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/vae/ltx-2.5-audio-vae-bf16.safetensors) | `models/vae/` | 01_T2V, 02_I2V, 03_First_Last, 04_Motion_Track, 05_Ingredients | 기본 |
| [`ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors) | `models/latent_upscale_models/` | 01_T2V, 02_I2V | 기본 |
| [`ltx-2.5-video-vae-bf16.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/vae/ltx-2.5-video-vae-bf16.safetensors) | `models/vae/` | 01_T2V, 02_I2V, 03_First_Last, 04_Motion_Track, 05_Ingredients | 기본 |
| [`gemma4-12b-with-proj-ltx-2.5-bf16.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors) | `models/text_encoders/` | 04_Motion_Track, 05_Ingredients | 기본 |
| [`gemma4_e2b_it_bf16.safetensors`](https://huggingface.co/Comfy-Org/gemma-4/resolve/main/text_encoders/gemma4_e2b_it_bf16.safetensors) | `models/text_encoders/` | 04_Motion_Track | 프롬프트 확장기를 사용할 때; JSON에 기본 연결된 경우 분리해야 생략 가능 |
| [`ltx-2.3-22b-ic-lora-motion-track-control-ref0.5.safetensors`](https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Motion-Track-Control/resolve/main/ltx-2.3-22b-ic-lora-motion-track-control-ref0.5.safetensors) | `models/loras/` | 04_Motion_Track | 기본 |
| [`ltx-2.5-22b-distilled-transformer-bf16.safetensors`](https://huggingface.co/Lightricks/LTX-2.5/resolve/main/diffusion_models/ltx-2.5-22b-distilled-transformer-bf16.safetensors) | `models/diffusion_models/` | 04_Motion_Track, 05_Ingredients | 기본 |
| [`ltx-2.3-22b-ic-lora-ingredients-0.9.safetensors`](https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients/resolve/main/ltx-2.3-22b-ic-lora-ingredients-0.9.safetensors) | `models/loras/` | 05_Ingredients | 기본 |

## Krea2

| 파일 | 설치 위치 | 단계 | 조건 |
|---|---|---|---|
| [`krea2_darkbrush.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/loras/krea2_darkbrush.safetensors) | `models/loras/` | 01_T2I | 선택(스타일 LoRA 하나를 켤 때) |
| [`krea2_turbo_fp8_scaled.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/diffusion_models/krea2_turbo_fp8_scaled.safetensors) | `models/diffusion_models/` | 01_T2I, 02_Identity_Edit | 기본 |
| [`qwen3vl_4b_fp8_scaled.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors) | `models/text_encoders/` | 01_T2I, 02_Identity_Edit | 기본 |
| [`qwen_image_vae.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/vae/qwen_image_vae.safetensors) | `models/vae/` | 01_T2I, 02_Identity_Edit, 03_Regional_MultiLoRA | 기본 |
| [`krea2_identity_edit_v1_2.safetensors`](https://huggingface.co/conradlocke/krea2-identity-edit/resolve/e28f7ffb7904b9a12ed48d9f6506368b25db20a0/krea2_identity_edit_v1_2.safetensors) | `models/loras/Krea2/` | 02_Identity_Edit | 기본 |
| [`Liara_T_Soni_Krea2_epoch_15.safetensors`](https://civitai.com/models/2818550?modelVersionId=3179233) | `models/loras/` | 03_Regional_MultiLoRA | 자리표시자 B 대체 예시 |
| [`Natacha_krea-2_v1_step2500.safetensors`](https://civitai.com/models/3050359?modelVersionId=3468821) | `models/loras/` | 03_Regional_MultiLoRA | 자리표시자 A 대체 예시 |
| [`face_yolov8m.pt`](https://huggingface.co/Bingsu/adetailer/blob/main/face_yolov8m.pt) | `models/ultralytics/bbox/` | 03_Regional_MultiLoRA | 선택(Detailer의 YOLO 감지; OpenCV 대체 경로 있음) |
| [`krea2_identity_edit_v1_2.safetensors`](https://huggingface.co/conradlocke/krea2-identity-edit/resolve/e28f7ffb7904b9a12ed48d9f6506368b25db20a0/krea2_identity_edit_v1_2.safetensors) | `models/loras/` | 03_Regional_MultiLoRA | 조건부(장면/의상 Edit 켤 때) |
| [`krea2_turbo_bf16.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/diffusion_models/krea2_turbo_bf16.safetensors) | `models/diffusion_models/` | 03_Regional_MultiLoRA | 기본 |
| [`qwen3vl_4b_bf16.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/text_encoders/qwen3vl_4b_bf16.safetensors) | `models/text_encoders/` | 03_Regional_MultiLoRA | 기본 |

## Qwen21

| 파일 | 설치 위치 | 단계 | 조건 |
|---|---|---|---|
| [`qwen3.5_9b_qwen_image_2.1_pe_t2i.int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/text_encoders/qwen3.5_9b_qwen_image_2.1_pe_t2i.int8_convrot.safetensors) | `models/text_encoders/` | 01_T2I | 프롬프트 확장기를 사용할 때; JSON에 기본 연결된 경우 분리해야 생략 가능 |
| [`qwen3vl_8b_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors) | `models/text_encoders/` | 01_T2I, 02_Image_Edit | 기본 |
| [`qwen_image_2.1_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/diffusion_models/qwen_image_2.1_int8_convrot.safetensors) | `models/diffusion_models/` | 01_T2I, 02_Image_Edit | 기본 |
| [`qwen_image_2.1_vae_bf16.safetensors`](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/vae/qwen_image_2.1_vae_bf16.safetensors) | `models/vae/` | 01_T2I, 02_Image_Edit | 기본 |
| [`qwen3.5_9b_qwen_image_2.1_pe_i2i.int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/text_encoders/qwen3.5_9b_qwen_image_2.1_pe_i2i.int8_convrot.safetensors) | `models/text_encoders/` | 02_Image_Edit | 프롬프트 확장기를 사용할 때; JSON에 기본 연결된 경우 분리해야 생략 가능 |

## 90-H3-Native

| 파일 | 설치 위치 | 단계 | 조건 |
|---|---|---|---|
| [`minimax_h3_audio_vae_fp32.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | `models/vae/` | 01_Video_T2V, 02_Video_I2V, 03_Video_Multi_Frame, 04_Video_Multi_Reference, 05_Video_Fun_Control | 참고용 / 기본 |
| [`minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors) | `models/loras/` | 01_Video_T2V, 02_Video_I2V | 참고용 / 기본 |
| [`minimax_h3_fl2va_pruned_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | `models/diffusion_models/` | 01_Video_T2V, 02_Video_I2V | 참고용 / 기본 |
| [`minimax_h3_video_vae_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | `models/vae/` | 01_Video_T2V, 02_Video_I2V, 03_Video_Multi_Frame, 04_Video_Multi_Reference, 05_Video_Fun_Control | 참고용 / 기본 |
| [`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | `models/text_encoders/` | 01_Video_T2V, 02_Video_I2V, 03_Video_Multi_Frame, 04_Video_Multi_Reference, 05_Video_Fun_Control | 참고용 / 기본 |
| [`minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors) | `models/loras/` | 03_Video_Multi_Frame, 04_Video_Multi_Reference, 05_Video_Fun_Control | 참고용 / 기본 |
| [`minimax_h3_ref2va_pruned_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | `models/diffusion_models/` | 03_Video_Multi_Frame, 04_Video_Multi_Reference, 05_Video_Fun_Control | 참고용 / 기본 |
| [`minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | `models/model_patches/` | 05_Video_Fun_Control | 참고용 / 기본 |
| [`rt_detr_v4-x-hgnet_fp16.safetensors`](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | `models/diffusion_models/` | 05_Video_Fun_Control | 참고용 / 기본 |
| [`sdpose_wholebody_fp16.safetensors`](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | `models/checkpoints/` | 05_Video_Fun_Control | 참고용 / 기본 |
| [`minimax_h3_image_pruned_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3-Image/resolve/main/diffusion_models/minimax_h3_image_pruned_int8_convrot.safetensors) | `models/diffusion_models/` | 11_Image_T2I, 12_Image_Edit | 참고용 / 기본 |
| [`minimax_h3_image_vae_fp16.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3-Image/resolve/main/vae/minimax_h3_image_vae_fp16.safetensors) | `models/vae/` | 11_Image_T2I, 12_Image_Edit | 참고용 / 기본 |
| [`qwen3.5_9b_w4a8_gptq.safetensors`](https://huggingface.co/Comfy-Org/Qwen3.5/resolve/main/text_encoders/qwen3.5_9b_w4a8_gptq.safetensors) | `models/text_encoders/` | 11_Image_T2I, 12_Image_Edit | 참고용 / H3-Image 프롬프트 보조 인코더; 편집 원본은 보조 경로가 켜져 있음 |
| [`qwen3vl_32b_minimax_h3_int8_convrot.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors) | `models/text_encoders/` | 11_Image_T2I, 12_Image_Edit | 참고용 / 기본 |
