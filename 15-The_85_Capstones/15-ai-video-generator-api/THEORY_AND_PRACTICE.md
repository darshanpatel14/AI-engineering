# Capstone 15: AI Video Generator API

## 1. High-Level Theory: The Asynchronous Bottleneck
Generating text from an LLM takes milliseconds. You open an HTTP connection, send a prompt, and the server replies immediately.

Generating a 5-second video using a Diffusion Model (like Sora, Runway Gen-3, or Luma DreamMachine) takes **3 to 10 minutes** of intense GPU compute.
If you try to hold a standard HTTP REST connection open for 10 minutes, your load balancer, reverse proxy (Nginx), or browser will automatically trigger a `504 Gateway Timeout` and close the connection.

### The Solution: Asynchronous Polling Architecture
To build an AI Video Generator, you must decouple the Request from the Delivery:
1. **Submit Job:** You send the prompt. The server immediately replies with HTTP 202 (Accepted) and gives you a `job_id`.
2. **Poll Status:** You run a `while` loop, pinging the server every 10 seconds asking: *"Is job_id 123 done?"*
3. **Retrieve:** Once the server replies `status: COMPLETED`, it provides a secure URL to download the `.mp4`.

## 2. Industry Frameworks: Webhooks vs Polling
While polling is easier to write, in high-scale enterprise systems, you use **Webhooks**. Instead of asking the server every 10 seconds, you provide a callback URL (`https://your-server.com/webhook/video_ready`). The AI provider will ping your server the exact millisecond the video finishes generating.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Blocking Web Server Crash**
> If you build a Flask or FastAPI app for users to generate videos, and you put the `while time.sleep(10)` polling loop inside the main API route, you will block the entire server thread. If 5 users request a video at the same time, your server will freeze, and no other users will be able to load the website.
> **Production Fix:** Video polling must happen in a background task queue (like Celery or Redis Queue) completely separate from the main web server threads.

> [!WARNING]
> **Infinite Loop Billing Drain**
> What happens if the Video Provider's GPU crashes silently, and the job gets stuck in `status: PROCESSING` forever? Your polling script will run infinitely.
> **Production Fix:** Always implement a hard timeout. E.g., `if poll_attempts > 60: raise TimeoutError()`.

## 4. Practice Lab
The `production_video_api.py` file demonstrates how to properly submit a job to a Video API (mocking the Luma API) and implement a safe, asynchronous polling loop with a hard timeout to retrieve the final `.mp4`.
