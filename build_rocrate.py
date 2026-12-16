#!/usr/bin/env python3
"""Generic RO-Crate 1.1 builder for RDF files.
Usage: build_rocrate.py SRC_DIR OUT_DIR --config config.json
config.json overrides CFG below; "files" lists {src, path, name, description} (src relative to SRC_DIR)."""
import argparse, hashlib, json, shutil
from pathlib import Path
import rdflib

CFG = {
 "name": "Campanian Ignimbrite findspots (RDF graph)",
 "description": "RDF (Turtle) graph of Campanian Ignimbrite (CI) archaeological findspots and site annotations, modelled with CIDOC CRM and the Fuzzy Spatial Linking (fsl) ontology. Packaged as an RO-Crate to serve as a FAIR Digital Object.",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "datePublished": "2026-12-16",
 "keywords": ["Campanian Ignimbrite","Linked Open Data","CIDOC CRM","Fuzzy Spatial Linking","FAIR Digital Object"],
 "authors": [
  {"id":"https://orcid.org/0000-0002-3246-3531","given":"Florian","family":"Thiery","affiliation":"Research Squirrel Engineers, Mainz, Germany"},
  {"id":"https://orcid.org/0009-0008-2877-3204","given":"Fiona","family":"Schenk","affiliation":"Johannes Gutenberg-Universität, Mainz, Germany"}],
 "repo": "https://github.com/Research-Squirrel-Engineers/GeoScience-FAIRification-LOD",
 "commit": None,
 "isBasedOn": ["https://doi.org/10.5281/zenodo.18814640"],
 "conformsTo": ["http://fuzzy-sl.squirrel.link/ontology/"],
 "files": [],
}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("outdir"); ap.add_argument("--config")
    a=ap.parse_args(); cfg=dict(CFG)
    if a.config: cfg.update(json.load(open(a.config)))
    out=Path(a.outdir); out.mkdir(parents=True,exist_ok=True)
    G=[]; parts=[]
    for i,f in enumerate(cfg["files"]):
        dst=out/f["path"]; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(Path(a.src)/f["src"],dst)
        g=rdflib.Graph(); g.parse(dst,format="turtle"); raw=dst.read_bytes()
        pv=f"#triples-{i}"
        G.append({"@id":f["path"],"@type":"File","name":f["name"],"description":f["description"],
          "encodingFormat":"text/turtle","contentSize":str(len(raw)),"sha256":hashlib.sha256(raw).hexdigest(),
          "conformsTo":[{"@id":x} for x in cfg["conformsTo"]],"license":{"@id":cfg["license"]},
          "additionalProperty":{"@id":pv}})
        G.append({"@id":pv,"@type":"PropertyValue","name":"RDF triples","value":len(g)})
        parts.append(f["path"]); print(f["path"],len(g),hashlib.sha256(raw).hexdigest())
    root={"@id":"./","@type":"Dataset","name":cfg["name"],"description":cfg["description"],
      "license":{"@id":cfg["license"]},"datePublished":cfg["datePublished"],"keywords":cfg["keywords"],
      "author":[{"@id":p["id"]} for p in cfg["authors"]],"creator":[{"@id":p["id"]} for p in cfg["authors"]],
      "codeRepository":{"@id":cfg["repo"]},"isBasedOn":[{"@id":x} for x in cfg["isBasedOn"]],
      "hasPart":[{"@id":p} for p in parts],"mainEntity":{"@id":parts[0]}}
    if cfg["commit"]: root["version"]=cfg["commit"]
    G=[{"@id":"ro-crate-metadata.json","@type":"CreativeWork","about":{"@id":"./"},"conformsTo":{"@id":"https://w3id.org/ro/crate/1.1"}},root]+G
    G.append({"@id":cfg["license"],"@type":"CreativeWork","name":"Creative Commons Attribution 4.0 International"})
    G.append({"@id":cfg["repo"],"@type":"SoftwareSourceCode","name":cfg["repo"].rsplit("/",1)[-1]+" (GitHub)"})
    for x in cfg["conformsTo"]: G.append({"@id":x,"@type":"CreativeWork","name":"Fuzzy Spatial Linking ontology (fsl)"})
    for x in cfg["isBasedOn"]: G.append({"@id":x,"@type":"CreativeWork","name":"GeoScience-FAIRification-LOD (Zenodo concept record)"})
    for p in cfg["authors"]:
        e={"@id":p["id"],"@type":"Person","givenName":p["given"],"familyName":p["family"],"name":p["given"]+" "+p["family"]}
        if p["affiliation"]: e["affiliation"]=p["affiliation"]
        G.append(e)
    json.dump({"@context":"https://w3id.org/ro/crate/1.1/context","@graph":G},open(out/"ro-crate-metadata.json","w"),indent=2,ensure_ascii=False)
main()
