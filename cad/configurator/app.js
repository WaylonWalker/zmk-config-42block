const $ = id => document.getElementById(id);
let schema, defaults, draft, result;
let busy = false;

function node(tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  if (className) element.className = className;
  return element;
}
function stale() {
  result = null;
  $("preview").hidden = true;
  $("render").removeAttribute("src");
  $("glb").disabled = $("source").disabled = true;
  $("status").textContent = "Draft changed. Build to validate geometry.";
}
function inputFor(spec, value, change, compact = false) {
  const label = node("label", undefined, compact ? "" : "field");
  const title = spec.title || "Value";
  label.append(node("span", title));
  const input = node("input");
  input.type = "number";
  input.step = "any";
  input.required = true;
  if (spec.minimum !== undefined) input.min = spec.minimum;
  if (spec.maximum !== undefined) input.max = spec.maximum;
  input.value = value;
  input.addEventListener("input", () => { change(input.valueAsNumber); stale(); });
  label.append(input);
  return label;
}
function renderFields() {
  const fields = $("fields");
  fields.replaceChildren();
  for (const [name, spec] of Object.entries(schema.properties)) {
    if (name === "schema_version") continue;
    const group = node("fieldset");
    group.append(node("legend", spec.title));
    if (spec.type === "array") {
      const rows = draft[name];
      rows.forEach((row, i) => {
        const section = node("div", undefined, "array-row");
        for (const [key, child] of Object.entries(spec.items.properties)) {
          section.append(inputFor(child, row[key], v => { rows[i][key] = v; }, true));
        }
        group.append(section);
      });
    } else {
      for (const [key, child] of Object.entries(spec.properties)) {
        group.append(inputFor(child, draft[name][key], v => { draft[name][key] = v; }));
      }
    }
    fields.append(group);
  }
}
async function request(path, payload) {
  const response = await fetch(path, {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)});
  const data = await response.json();
  if (!response.ok) {
    const error = new Error(data.error || "Request failed");
    error.log = data.log;
    throw error;
  }
  return data;
}
function download(name, blob) {
  const url = URL.createObjectURL(blob);
  const anchor = node("a");
  anchor.href = url; anchor.download = name; anchor.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function binaryBlob(encoded, type) {
  return new Blob([Uint8Array.from(atob(encoded), c => c.charCodeAt(0))], {type});
}
function setBusy(value) {
  busy = value;
  for (const id of ["reset","import","export","build","kind"]) $(id).disabled = value;
  for (const input of $("fields").querySelectorAll("input")) input.disabled = value;
}
function report(error) {
  $("status").textContent = error.message;
  $("log").textContent = error.log || "";
}
function validFields() {
  return $("fields").reportValidity();
}
async function init() {
  const [schemaResponse, defaultsResponse] = await Promise.all([fetch("/api/schema"), fetch("/api/defaults")]);
  if (!schemaResponse.ok || !defaultsResponse.ok) throw new Error("Could not load parameter contract");
  schema = await schemaResponse.json(); defaults = await defaultsResponse.json(); draft = structuredClone(defaults);
  renderFields(); stale();
  $("status").textContent = "Ready. Edit parameters or build a native preview.";
  $("reset").onclick = () => { draft = structuredClone(defaults); renderFields(); stale(); };
  $("kind").onchange = stale;
  $("import").onchange = async event => {
    const file = event.target.files[0];
    if (!file || busy) return;
    try {
      if (file.size > 64 * 1024) throw new Error("Configuration file is too large");
      const candidate = JSON.parse(await file.text());
      await request("/api/validate",{parameters:candidate});
      draft = candidate; renderFields(); stale();
    } catch (error) { report(error); }
    event.target.value = "";
  };
  $("export").onclick = async () => {
    if (busy || !validFields()) return;
    try {
      const candidate = structuredClone(draft);
      await request("/api/validate",{parameters:candidate});
      download("portajohn-caps.json",new Blob([JSON.stringify(candidate,null,2)+"\n"],{type:"application/json"}));
    } catch (error) { report(error); }
  };
  $("build").onclick = async () => {
    if (busy || !validFields()) return;
    stale(); setBusy(true);
    $("status").textContent = "Running pinned Sculta in strict mode…";
    $("log").textContent = "";
    try {
      const kind = $("kind").value;
      result = await request("/api/build",{kind,parameters:structuredClone(draft)});
      if (result.status !== "STRICT_PASS") throw new Error("Unexpected build result");
      $("render").src = "data:image/png;base64,"+result.png_base64;
      $("preview").hidden = false;
      $("provenance").textContent = "Sculta revision "+result.engine_revision.slice(0,12)+" · source "+result.source_sha256.slice(0,12);
      $("status").textContent = "Strict pass — experimental model, fit unverified";
      $("log").textContent = result.log;
      $("glb").disabled = $("source").disabled = false;
    } catch (error) { report(error); }
    finally { setBusy(false); }
  };
  $("glb").onclick = () => { if(result) download($("kind").value+"-cap.glb",binaryBlob(result.glb_base64,"model/gltf-binary")); };
  $("source").onclick = () => { if(result) download($("kind").value+"-cap.sculta",new Blob([result.source],{type:"text/plain"})); };
}
init().catch(report);
