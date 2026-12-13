import fs from 'node:fs';
import assert from 'node:assert/strict';

const bank = JSON.parse(fs.readFileSync(new URL('../data/questions.json',import.meta.url),'utf8'));
const subjects = new Set(bank.subjects.map(s=>s.id));
const ids = new Set();
const prompts = new Set();
assert.ok(bank.questions.length>=100,'The starter bank must contain at least 100 questions');
for(const q of bank.questions){
  assert.ok(typeof q.id==='string'&&q.id.length,'Every question needs an ID');
  assert.ok(!ids.has(q.id),`Duplicate ID: ${q.id}`);ids.add(q.id);
  assert.ok(subjects.has(q.subject),`Unknown subject: ${q.id}`);
  assert.ok(typeof q.question==='string'&&q.question.length>=15,`Missing question: ${q.id}`);
  assert.ok(!prompts.has(q.question.toLowerCase()),`Duplicate question: ${q.id}`);prompts.add(q.question.toLowerCase());
  assert.ok(Array.isArray(q.options)&&q.options.length===4,`Expected 4 options: ${q.id}`);
  assert.equal(new Set(q.options).size,4,`Repeated options: ${q.id}`);
  assert.ok(Number.isInteger(q.answer)&&q.answer>=0&&q.answer<4,`Bad answer index: ${q.id}`);
  assert.ok(typeof q.explanation==='string'&&q.explanation.length>=20,`Missing explanation: ${q.id}`);
}
console.log(`PASS: ${bank.questions.length} unique, well-formed original MCQs in ${subjects.size} subject categories.`);
