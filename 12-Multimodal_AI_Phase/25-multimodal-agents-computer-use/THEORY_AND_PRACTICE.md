# Topic 25: Multimodal Agents (Computer Use)

## 1. High-Level Theory: AI Using a Mouse and Keyboard
We end Phase 12 with the ultimate application of Multimodal AI: **Computer Use**.
A Computer Use Agent looks at a screenshot of your laptop, decides what to do, and generates physical X/Y coordinates to move your mouse and click on things.

### How it works
1. **The Eyes:** The AI takes a screenshot of your desktop. 
2. **The Grid:** It overlays a mathematical grid on the screenshot (using high-resolution patching).
3. **The Brain:** The LLM receives the user prompt ("Cancel my Amazon order"). It looks at the screen, finds the "Orders" button, and calculates its exact pixel coordinates (e.g., `[X: 450, Y: 120]`).
4. **The Action:** The LLM outputs a tool call: `mouse_click(450, 120)`. 
5. **The Loop:** A python script executes the click, takes a *new* screenshot, and sends it back to the AI to verify the click worked.

## 2. Industry Standard Frameworks
- **Claude 3.5 Sonnet (Computer Use API):** Anthropic released the first major API specifically trained to output mouse/keyboard coordinates from screenshots.
- **OSWorld Benchmark:** The standard test to see if an AI can successfully navigate an operating system.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Blind Click of Death**
> If a webpage is loading slowly, the AI might look at the screen, decide to click `[X: 500, Y: 500]` where the "Submit" button *should* be, but actually click a malicious pop-up ad that loaded instead.
> **Production Fix:** You must build verification loops. The AI must explicitly verify the DOM or the visual state has stabilized before executing physical clicks. Furthermore, run Computer Use agents strictly inside sandboxed Docker containers.

## 4. Practice Lab
The `production_computer_use.py` file simulates the exact loop used by Anthropic's Computer Use API, showing how an AI translates visual intent into physical mouse coordinates.
