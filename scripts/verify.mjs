import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import path from 'node:path';
const root=path.resolve(import.meta.dirname,'..');
const course=JSON.parse(fs.readFileSync(path.join(root,'dist/course.json')));
const jobs=JSON.parse(fs.readFileSync(path.join(root,'scripts/audio-jobs.json')));
assert.deepEqual([course.letters.length,course.words.length,course.phrases.length],[40,86,43]);
const ids=Object.values(course).flat().map(x=>x.id);
assert.equal(new Set(ids).size,169);
for(const [id,text] of Object.entries(jobs)){
 assert.ok(text.length>0);
 assert.ok(fs.statSync(path.join(root,'dist/assets/audio',id+'.mp3')).size>500,'Missing audio '+id);
}
for(const w of course.words){
 assert.ok(w.origin?.original && w.origin?.why && w.origin?.association,'Missing word explanation '+w.k);
 assert.ok(['hanja','loan','native','mixed','name'].includes(w.origin.kind));
 for(const related of w.connections)assert.ok(course.words.some(x=>x.k===related.k),'Unresolved related card '+related.k);
}
const nodes=new Map();
const context=vm.createContext({document:{getElementById(id){if(!nodes.has(id))nodes.set(id,{value:''});return nodes.get(id)}}});
vm.runInContext(fs.readFileSync(path.join(root,'dist/app.js'),'utf8').replace(/init\(\);\s*$/,''),context);
// Exercise the actual composition and decomposition functions over all modern syllables.
for(let n=0xac00;n<=0xd7a3;n++){
 const char=String.fromCharCode(n);
 const d=vm.runInContext(`decompose(${JSON.stringify(char)})`,context);
 nodes.set('initial',{value:String(d.l)});nodes.set('medial',{value:String(d.v)});nodes.set('final',{value:String(d.t)});
 assert.equal(vm.runInContext('getSyllable()',context),char);
}
assert.equal(vm.runInContext('decompose("A")',context),null);
const srt='1\r\n00:00:01,000 --> 00:00:03,200\r\n<i>안녕하세요.</i>\r\n你好。\r\n\r\n2\r\n00:00:04,000 --> 00:00:05,000\r\n뮤지컬을 좋아해요.\r\n我喜欢音乐剧。';
const parsed=vm.runInContext(`parseSrt(${JSON.stringify(srt)})`,context);
assert.equal(parsed.length,2);assert.equal(parsed[0].ko,'안녕하세요.');assert.equal(parsed[0].translation,'你好。');
assert.equal(vm.runInContext('parseSrt("arbitrary input").length',context),0);
vm.runInContext(`validIds=new Set(${JSON.stringify(ids)})`,context);
const state=vm.runInContext('validateState({known:["v0","v0","bad"],fav:["p0","../bad"],attempts:4,correct:8})',context);
assert.equal(state.known.length,1);assert.equal(state.fav.length,1);assert.equal(state.correct,4);
assert.equal(vm.runInContext(`esc(${JSON.stringify('<script>"&')})`,context),'&lt;script&gt;&quot;&amp;');
console.log('Passed: all 11,172 syllable round trips; bilingual SRT; safe progress imports; escaping; 169 entries and '+Object.keys(jobs).length+' bundled audio clips.');
