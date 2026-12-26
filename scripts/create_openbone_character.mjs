import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { DocumentStore, createDocument, serialize, validate } from "@openbone/core";

const output = resolve("examples/character/baby_hero.obone");
const store = new DocumentStore(createDocument("Baby Hero - reusable character rig"));

function addBone(name, parent, x, y, rotation, length) {
  store.apply("addBone", { name, parent, x, y, rotation, length });
}

function addPart(name, bone, shape, width, height, fill) {
  store.apply("addSlot", { name, bone });
  try {
    store.apply("addShape", { slot: name, shape, width, height, fill });
  } catch (error) {
    if (shape === "ellipse") {
      store.apply("addShape", { slot: name, shape: "rect", width, height, fill });
    } else {
      throw error;
    }
  }
}

addBone("torso", "root", 0, 26, 0, 96);
addBone("neck", "torso", 0, 88, 0, 18);
addBone("head", "neck", 0, 18, 0, 48);
addBone("upper_arm_L", "torso", -27, 72, 155, 48);
addBone("forearm_L", "upper_arm_L", 0, 48, -8, 42);
addBone("upper_arm_R", "torso", 27, 72, 25, 48);
addBone("forearm_R", "upper_arm_R", 0, 48, 8, 42);
addBone("thigh_L", "root", -14, 0, -92, 58);
addBone("shin_L", "thigh_L", 0, 58, 0, 54);
addBone("thigh_R", "root", 14, 0, -88, 58);
addBone("shin_R", "thigh_R", 0, 58, 0, 54);

addPart("torso_art", "torso", "rect", 54, 92, "#293b55");
addPart("neck_art", "neck", "rect", 18, 24, "#dcae91");
addPart("head_art", "head", "ellipse", 62, 68, "#e9b995");
addPart("hair_art", "head", "rect", 62, 19, "#382d32");
addPart("arm_L_art", "upper_arm_L", "rect", 17, 54, "#293b55");
addPart("forearm_L_art", "forearm_L", "rect", 15, 48, "#dcae91");
addPart("arm_R_art", "upper_arm_R", "rect", 17, 54, "#293b55");
addPart("forearm_R_art", "forearm_R", "rect", 15, 48, "#dcae91");
addPart("thigh_L_art", "thigh_L", "rect", 22, 62, "#202631");
addPart("shin_L_art", "shin_L", "rect", 19, 58, "#202631");
addPart("thigh_R_art", "thigh_R", "rect", 22, 62, "#202631");
addPart("shin_R_art", "shin_R", "rect", 19, 58, "#202631");

store.apply("createAnimation", { name: "walk", duration: 1.2 });
function keys(id, animation, property, values) {
  store.apply("setKeys", {
    animation,
    target: "bone",
    id,
    property,
    keys: values
  });
}
keys("upper_arm_L", "walk", "rotation", [
  { time: 0, value: 155, curve: "easeInOut" },
  { time: 0.6, value: 125, curve: "easeInOut" },
  { time: 1.2, value: 155 }
]);
keys("upper_arm_R", "walk", "rotation", [
  { time: 0, value: 25, curve: "easeInOut" },
  { time: 0.6, value: 55, curve: "easeInOut" },
  { time: 1.2, value: 25 }
]);
keys("thigh_L", "walk", "rotation", [
  { time: 0, value: -92, curve: "easeInOut" },
  { time: 0.6, value: -68, curve: "easeInOut" },
  { time: 1.2, value: -92 }
]);
keys("thigh_R", "walk", "rotation", [
  { time: 0, value: -88, curve: "easeInOut" },
  { time: 0.6, value: -112, curve: "easeInOut" },
  { time: 1.2, value: -88 }
]);

store.apply("createAnimation", { name: "wave", duration: 1.6 });
keys("upper_arm_R", "wave", "rotation", [
  { time: 0, value: 25, curve: "easeInOut" },
  { time: 0.4, value: 75, curve: "easeInOut" },
  { time: 0.8, value: 35, curve: "easeInOut" },
  { time: 1.2, value: 75, curve: "easeInOut" },
  { time: 1.6, value: 25 }
]);

const issues = validate(store.doc);
const errors = issues.filter((item) => item.level === "error");
if (errors.length) {
  console.error(JSON.stringify(errors, null, 2));
  process.exit(1);
}
mkdirSync(dirname(output), { recursive: true });
writeFileSync(output, serialize(store.doc, true), "utf8");
console.log("Created " + output);
console.log("OpenBone validation: " + issues.length + " issue(s).");
console.log("Animations: walk cycle and wave gesture.");
