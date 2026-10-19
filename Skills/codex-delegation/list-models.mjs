// Lists the models and reasoning levels the signed-in Codex account offers, through the Codex App Server's
// read-only model/list call. Usage: node list-models.mjs   (needs the Codex CLI on PATH and a Codex login)
import { spawn } from "node:child_process";
import { createInterface } from "node:readline";

const child = spawn("codex", ["app-server"], { shell: true, stdio: ["pipe", "pipe", "ignore"] });
const lines = createInterface({ input: child.stdout });
const pending = new Map();
let nextId = 0;
lines.on("line", (line) => {
  let message;
  try { message = JSON.parse(line); } catch { return; }
  if (message.id !== undefined && pending.has(message.id)) { pending.get(message.id)(message); pending.delete(message.id); }
});
const call = (method, params) => new Promise((resolve) => {
  const id = ++nextId;
  pending.set(id, resolve);
  child.stdin.write(JSON.stringify({ jsonrpc: "2.0", id, method, params }) + "\n");
});
const timer = setTimeout(() => { console.error("No answer from codex app-server within 30 s."); child.kill(); process.exit(1); }, 30_000);
await call("initialize", { clientInfo: { name: "model_list", title: "Model list", version: "1.0.0" } });
child.stdin.write(JSON.stringify({ jsonrpc: "2.0", method: "initialized", params: {} }) + "\n");
const reply = await call("model/list", {});
const models = reply.result?.data ?? reply.result?.models ?? [];
for (const model of models) {
  const efforts = (model.supportedReasoningEfforts ?? []).map((effort) => effort.reasoningEffort ?? effort).join("/");
  console.log([model.id ?? model.model, model.isDefault ? "(default)" : "", `efforts ${efforts}`,
    `default ${model.defaultReasoningEffort ?? "-"}`, model.description ?? ""].filter(Boolean).join(" | "));
}
if (!models.length) console.log(JSON.stringify(reply).slice(0, 1500));
clearTimeout(timer);
child.kill();
process.exit(0);
