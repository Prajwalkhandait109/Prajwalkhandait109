<p align="center">
<picture>
  <source media="(max-width: 620px)" srcset="./assets/profile-mobile.svg">
  <img src="./profile.svg" width="100%" alt="Prajwal Khandait · Software Engineer · Python Backend and Applied AI">
</picture>
</p>

<p align="center">
  <a href="https://portfolio-pjk7pd.amplify.app/portfolio/"><strong>Portfolio</strong></a> &nbsp; · &nbsp;
  <a href="https://portfolio-pjk7pd.amplify.app/Prajwal_Khandait_Resume.pdf"><strong>Résumé</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/prajwal-khandait-03a1a2256/"><strong>LinkedIn</strong></a>
</p>

I built the video capture workflow for [Order Recorder](#order-recorder), which handles **200+ recordings a day across 20+&nbsp;installations**.

I’m a Software Developer Intern at IAM Pvt. Ltd., where I build Python APIs and deploy computer vision models. I graduated in June 2026 with a B.Tech in CSE (AI & ML).

**Open to full-time backend and applied AI roles in India.** [Get&nbsp;in&nbsp;touch](https://portfolio-pjk7pd.amplify.app/portfolio/#contact)

## Engineering highlights

### [Face recognition platform](https://portfolio-pjk7pd.amplify.app/work/face-recognition-platform/)

I built and deployed a FastAPI service that queues recognition jobs in RabbitMQ so uploads can finish without waiting for inference. Workers use pgvector to search only the requesting organization’s enrolled faces.

Model inference averaged **0.79 seconds** on an Intel Core i5-14500 CPU. [Simulate&nbsp;a&nbsp;burst&nbsp;of&nbsp;uploads](https://portfolio-pjk7pd.amplify.app/work/face-recognition-platform/#try-it)

### [Order Recorder](https://portfolio-pjk7pd.amplify.app/work/video-evidence-capture/)

A barcode scan triggers a clip that starts before the scan itself. I used FFmpeg and RTSP playback to fetch that earlier footage by timestamp.

During a network storage outage, the recorder saves clips locally while disk space lasts and syncs them when storage returns. [Simulate&nbsp;a&nbsp;storage&nbsp;outage](https://portfolio-pjk7pd.amplify.app/work/video-evidence-capture/#try-it)

### [Raspberry Pi people counter](https://portfolio-pjk7pd.amplify.app/work/edge-video-analytics/)

At 256 × 256 pixels, YOLOv8 ran at **7–9 frames per second** on a Raspberry Pi 4 CPU with ONNX Runtime. Smaller frames made distant people harder to detect.

I tracked each person across frames and added a margin around the counting line to reduce double counts when someone paused there. [Try&nbsp;different&nbsp;frame&nbsp;rates](https://portfolio-pjk7pd.amplify.app/work/edge-video-analytics/#try-it)

## Tools and languages

<!-- Brand icons from https://simpleicons.org/ -->
<p align="center">
  <img src="./assets/python.svg" alt="Python" width="136">
  <img src="./assets/fastapi.svg" alt="FastAPI" width="136">
  <img src="./assets/postgresql.svg" alt="PostgreSQL" width="136">
  <img src="./assets/redis.svg" alt="Redis" width="136">
  <br>
  <img src="./assets/opencv.svg" alt="OpenCV" width="136">
  <img src="./assets/yolo.svg" alt="YOLOv8" width="136">
  <img src="./assets/onnx.svg" alt="ONNX Runtime" width="136">
  <img src="./assets/ffmpeg.svg" alt="FFmpeg" width="136">
  <br>
  <img src="./assets/docker.svg" alt="Docker" width="136">
  <img src="./assets/linux.svg" alt="Linux" width="136">
  <img src="./assets/rabbitmq.svg" alt="RabbitMQ" width="136">
  <img src="./assets/raspberrypi.svg" alt="Raspberry Pi" width="136">
</p>

## GitHub analytics

<p align="center">
  <a href="https://github.com/Prajwalkhandait109?tab=repositories"><img src="./assets/stats.svg" width="352" alt="Public GitHub activity for Prajwal Khandait"></a>
  <a href="https://github.com/Prajwalkhandait109?tab=repositories"><img src="./assets/languages.svg" width="352" alt="Number of original public repositories by primary language"></a>
</p>
