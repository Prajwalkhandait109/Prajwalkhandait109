# Hi, I’m Prajwal Khandait

I build Python APIs and computer vision systems. I’m a Software Developer Intern at IAM Pvt. Ltd. and a 2026 Computer Science and Engineering graduate specializing in AI and machine learning.

I’m looking for full-time backend or applied AI roles in India.

[Portfolio](https://portfolio-pjk7pd.amplify.app/portfolio/) · [LinkedIn](https://www.linkedin.com/in/prajwal-khandait-03a1a2256/)

## Engineering decisions from my internship

### [How can an app keep working while a model processes an image?](https://portfolio-pjk7pd.amplify.app/work/face-recognition-platform/)

For **Face AI**, I used RabbitMQ to queue inference work and callbacks to return results. Each search only compares faces enrolled by the requesting organization. Model inference averaged 0.79 seconds, excluding queue time and callback delivery.

### [What happens to a recording when network storage goes offline?](https://portfolio-pjk7pd.amplify.app/work/video-evidence-capture/)

**Order Recorder** can save footage locally while space is available and sync it when storage reconnects. The system handled 200+ recordings per day across 20+ installations.

### [How much computer vision can run on a Raspberry Pi 4?](https://portfolio-pjk7pd.amplify.app/work/edge-video-analytics/)

For **AI Gateway**, I ran YOLOv8 with ONNX Runtime on the Pi’s CPU at 7–9 FPS using 256 × 256 inputs. I tracked people across frames and added a margin around the counting line to reduce duplicate counts when someone stopped near it.

## Personal projects

- [Portfolio](https://github.com/Prajwalkhandait109/Portfolio) — My Next.js site with diagrams and case studies, hosted on AWS Amplify.
- [Diabetic retinopathy detection](https://github.com/Prajwalkhandait109/Diabetic_Retinopathy_detection) — A computer vision project exploring retinal image classification.
