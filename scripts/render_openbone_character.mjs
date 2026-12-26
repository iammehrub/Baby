import { mkdirSync } from "node:fs";
import { resolve } from "node:path";
import { spawnSync } from "node:child_process";

const root = resolve(".");
const output = resolve(root, "output", "openbone", "baby_hero_walk.png");
mkdirSync(resolve(root, "output", "openbone"), { recursive: true });

const executable = process.platform === "win32"
  ? resolve(root, "node_modules", ".bin", "openbone.cmd")
  : resolve(root, "node_modules", ".bin", "openbone");

const args = [
  "render",
  "examples/character/baby_hero.obone",
  "--animation", "walk",
  "--time", "0.5",
  "--out", output
];

const result = spawnSync(executable, args, {
  cwd: root,
  stdio: "inherit",
  shell: process.platform === "win32"
});

if (result.error) {
  console.error("Could not start OpenBone CLI:", result.error.message);
  process.exit(1);
}
if (result.status !== 0) {
  process.exit(result.status ?? 1);
}
console.log("Rendered " + output);
