<img src="./profile.svg" alt="Prajwal Khandait — Python Backend and Computer Vision" width="100%">

<p align="center">
  <a href="https://portfolio-pjk7pd.amplify.app/portfolio/"><strong>Portfolio ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://portfolio-pjk7pd.amplify.app/Prajwal_Khandait_Resume.pdf"><strong>Résumé ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/prajwal-khandait-03a1a2256/"><strong>LinkedIn ↗</strong></a>
</p>

I’m Prajwal, a **Software Developer Intern at IAM Pvt. Ltd.** I build Python APIs and computer vision systems, from face recognition services to people counters that run on a Raspberry Pi.

I graduated in 2026 with a B.Tech in CSE (AI & ML). I’m **open to full-time backend and applied AI roles in India**.

## Engineering highlights

### [Face AI ↗](https://portfolio-pjk7pd.amplify.app/work/face-recognition-platform/) · Inference without blocking the app

I used RabbitMQ to queue image processing jobs so the app could continue while a worker checked for a match. The worker searched only the requesting organization’s enrolled faces and returned the result by callback.

Model inference averaged **0.79 seconds**, excluding time in the queue and callback delivery.

### [Order Recorder ↗](https://portfolio-pjk7pd.amplify.app/work/video-evidence-capture/) · Recording through storage outages

When network storage went offline, the recorder saved footage locally while disk space was available. It synced the files when the connection returned.

The system handled **200+ daily recordings** across **20+ installations**.

### [AI Gateway ↗](https://portfolio-pjk7pd.amplify.app/work/edge-video-analytics/) · Counting people on a Raspberry Pi

I tracked people across frames and added a margin around the counting line to reduce double counts when someone paused near it.

YOLOv8 ran at **7–9 FPS** on a Raspberry Pi 4 CPU with ONNX Runtime and 256 × 256 inputs.

## Tools I work with

**Backend** &nbsp; `Python` `FastAPI` `PostgreSQL` `RabbitMQ` `Redis`<br>
**Vision** &nbsp; `OpenCV` `YOLOv8` `ONNX Runtime` `FFmpeg`<br>
**Infrastructure** &nbsp; `Docker` `Linux` `MinIO` `AWS Amplify`

## Personal projects

- **[Portfolio](https://github.com/Prajwalkhandait109/Portfolio)** · Next.js site with architecture diagrams and case studies, hosted on AWS Amplify.
- **[Diabetic retinopathy detection](https://github.com/Prajwalkhandait109/Diabetic_Retinopathy_detection)** · An academic project exploring retinal image classification.
