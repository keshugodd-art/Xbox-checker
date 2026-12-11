file = await doc.get_file()
buf = io.BytesIO()
await file.download_to_memory(buf)
text = buf.getvalue().decode("utf-8", errors="ignore")

# 1. Extract anything that looks like user:pass
raw_combos = parse_combos_from_text(text)
if not raw_combos:
    await update.message.reply_text(f"{doc.file_name}: no combos found.")
    async with stats_lock: stats["files_rejected"] += 1
    return

# 2. Filter down to only whitelisted domains (ignores headers/ads)
from xbox_core import filter_valid_combos
clean_combos = filter_valid_combos(raw_combos)

# 3. Reject ONLY if nothing survived
if not clean_combos:
    await update.message.reply_text(
        f"{doc.file_name}: rejected — no allowed domains found.")
    async with stats_lock: stats["files_rejected"] += 1
    return

# 4. Accept & queue — only the clean combos go into the stack
async with stats_lock: stats["files_received"] += 1
await file_queue.put((doc.file_name, clean_combos))
await update.message.reply_text(
    f"Queued {doc.file_name} — {len(clean_combos)} valid combos "
    f"(filtered from {len(raw_combos)} raw) "
    f"(queue {file_queue.qsize()}/{config.STACK_LIMIT})"
)
