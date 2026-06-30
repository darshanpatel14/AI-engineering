# Topic 08: Memory Blocks (Sleep Time Compute)

## 1. High-Level Theory: The Night Shift
In Topic 07, we learned that Agents must maintain "Core Memory" (a summary of user facts) so they don't exceed their context limits.

But asking an LLM to actively curate its memory *while* it is trying to answer a user's coding question is extremely distracting. It splits the LLM's attention, increasing token costs and latency during real-time interactions.

**Sleep Time Compute (Offline Memory Consolidation)** solves this.
It mirrors human biology. When you are awake, you just react to the world. When you sleep, your brain consolidates short-term memories into long-term memories.

### How it works:
1. **Daytime (Real-time):** The Agent just chats with the user. All messages are dumped into a raw `conversations` database table. No summarization happens.
2. **Nighttime (CRON Job):** At 3:00 AM, a background worker wakes up. It pulls the massive chat log from the day. It runs a heavy LLM summarization pipeline to extract new facts, updates the `user_persona` memory block, and builds the Vector DB.
3. **Next Morning:** The Agent wakes up with a perfectly structured, tiny Core Memory block ready for the new day.

### Why this matters
This guarantees lightning-fast user response times during the day while maintaining deep, persistent personalization over months of usage.

## 2. Industry Standard Frameworks
- **Mem0 / Zep:** Frameworks that provide background graph-extraction and memory consolidation pipelines out of the box.
- **BullMQ / Celery:** Standard task queues used to schedule the "Night Shift" jobs.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Overwrite Bug**
> If your Nightly summarizer says: `"Summarize this chat log and write it to the Core Memory"`, it might completely overwrite the memory from 6 months ago. 
> **Production Fix:** You must pass the *existing* Core Memory into the Nightly prompt: `"Here is the CURRENT memory. Here is today's chat log. UPDATE the current memory by merging in any new facts, without losing old facts."`

## 4. Practice Lab
The `production_memory_blocks.py` file simulates the "Sleep Time Compute" pattern, showing how raw chat logs are processed asynchronously to maintain a clean Core Memory block without slowing down user interactions.
