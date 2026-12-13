# AI 3D Studio — Unlimited Free

Prompt se ultra-realistic look wala 3D model banao, 360 degree ghumao, GLB download karo.

## Unlimited + Fully Free
- No paywall, no credits, no generation/export limit in our engine.
- Core generation browser me instant local procedural engine se hota hai — sleeping server ka wait nahi.
- AI Realism Enhancer: Normal / Realistic / Ultra Realistic. AI/rules model type ke hisab se PBR, micro-details, dirt/wear, seams/panel gaps, lighting/AO feel add karte hain.
- Agar Hugging Face GPU / Render / AI endpoint quota ya sleep par ruk jaye, local engine fallback se generation/export kabhi block nahi hota.

## Stack (satya guide)
GitHub source/backup • Hugging Face AI models/hosting/GPU experiments • Render Python backend • Three.js 360 viewer/GLB preview • Blender processing/optimization • Capacitor Android APK • Vercel frontend.

## Use
Examples: `saffron kurta dhoti wala sage character`, `blue GT40 style classic race car`, `golden hour avenue street`, `bada neem tree`.
Generate -> 360 rotate -> GLB Download / PNG Preview. Apna GLB import bhi hota hai.

## Honest limit
Models realistic game-style PBR procedural hain; asli photo/scan photoreal guarantee nahi. True AI mesh APIs/GPU free quota limited hote hain, isliye unlimited core apna engine hai, AI spec/realism enhance karta hai.

## Backend / Blender / APK
- `backend/main.py` FastAPI optional spec enhancer, `render.yaml` free Render deploy.
- `blender/optimize_glb.py` headless decimate/LOD GLB optimizer.
- `capacitor.config.ts` Android APK phase config; webDir `public`.
