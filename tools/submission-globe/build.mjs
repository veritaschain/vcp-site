// Run with the pinned Natural Earth file described in assets/maps/README.md.
import {readFileSync, writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {build} from 'esbuild';
import {geoArea} from 'd3-geo';
import {topology} from 'topojson-server';
import {feature, quantize} from 'topojson-client';
import {presimplify, simplify} from 'topojson-simplify';

const source = readFileSync(process.argv[2]);
if (createHash('sha256').update(source).digest('hex') !== '3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb') {
  throw Error('Unexpected Natural Earth source');
}
process.chdir(fileURLToPath(new URL('.', import.meta.url)));
const rows = JSON.parse(execFileSync('python3', ['-c', `
import csv, json
with open('../../standardization/submissions/countries.csv', encoding='utf-8') as f:
    print(json.dumps(list(csv.DictReader(f))))
`]));
const records = {};
for (const row of rows) {
  const kind = [row.vap_dates_jst && 'VAP', row.vcp_dates_jst && 'VCP'].filter(Boolean).join(' · ');
  if (!kind || records[row.code]) throw Error('Invalid directory entry ' + row.code);
  records[row.code] = {en:row.en, ja:row.ja, zh:row.zh, kind};
}

// Simplify shared borders once. Keep small destinations visible as separate points.
const countries = [];
const markers = {GI:[-5.35, 36.14]};
for (const {properties:p, geometry:g} of JSON.parse(source).features) {
  const id = p.ISO_A2_EH || p.ISO_A2;
  const polygons = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
  const coordinates = polygons.filter(ring => geoArea({type:'Polygon', coordinates:ring}) > 0.000001);
  if (coordinates.length) countries.push({type:'Feature', id, geometry:{type:'MultiPolygon',coordinates}});
  if (records[id] && geoArea(g) < 0.00020 && p.ADM0_A3 !== 'IOA' && id !== 'AU') {
    markers[id] = [p.LABEL_X, p.LABEL_Y].map(x => +x.toFixed(2));
  }
}
const mesh = topology({land:{type:'FeatureCollection',features:countries}});
const world = quantize(simplify(presimplify(mesh), 0.025), 36001);
const shapes = feature(world, world.objects.land).features;
for (const shape of shapes) {
  if (geoArea(shape) > 1) throw Error('Check polygon winding for ' + shape.id);
}
for (const id of Object.keys(records)) {
  if (!markers[id] && !shapes.some(d => d.id === id && geoArea(d) > 0)) throw Error('Missing ' + id);
}
const save = (path, data) => writeFileSync('../../assets/' + path, data);
save('maps/submissions-20261224.json', JSON.stringify({world, markers, records})+'\n');

const bundle = await build({
  stdin: {contents: 'export {geoOrthographic, geoPath, geoGraticule} from "d3-geo"; export {feature} from "topojson-client";', resolveDir:process.cwd()},
  bundle:true, write:false, minify:true, format:'esm', target:'es2019', metafile:true,
  banner:{js:'/*! D3 Geo + TopoJSON | Notices: globe-geo-LICENSE.txt | tools/submission-globe/build.mjs */'}
});
const libraries = [...new Set(Object.keys(bundle.metafile.inputs).filter(n => n.startsWith('node_modules/')).map(p => p.split('/')[1]))];
const licenses = libraries.sort().map(lib => {
  const base = 'node_modules/' + lib;
  return lib + ' ' + JSON.parse(readFileSync(base+'/package.json')).version + '\n' + readFileSync(base+'/LICENSE','utf8');
});
save('vendor/globe-geo-LICENSE.txt', licenses.join('\n'));
save('vendor/globe-geo.min.js', bundle.outputFiles[0].text);
console.log(shapes.length, 'shapes,', Object.keys(records).length, 'records,', Object.keys(markers).length, 'small markers');
