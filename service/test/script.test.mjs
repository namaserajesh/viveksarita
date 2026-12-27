// The script switcher (web/js/script.js): stored Devanagari written in IAST, Telugu or Tamil letters.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { transliterate } from '../../web/js/script.js';

const GITA_1_1 = 'धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः ।\nमामकाः पाण्डवाश्चैव किमकुर्वत सञ्जय ॥ १ ॥';

test('IAST: inherent a, virama, signs, anusvara, visarga, dandas and digits', () => {
  assert.equal(transliterate(GITA_1_1, 'latn'),
    'dharmakṣetre kurukṣetre samavetā yuyutsavaḥ |\nmāmakāḥ pāṇḍavāścaiva kimakurvata sañjaya || 1 ||');
  assert.equal(transliterate('कृष्णं वन्दे जगद्गुरुम्', 'latn'), 'kṛṣṇaṃ vande jagadgurum');
  assert.equal(transliterate('तं तथा कृपयाऽविष्टम् ॐ', 'latn'), 'taṃ tathā kṛpayā’viṣṭam oṃ');
  assert.equal(transliterate('ळ ऱ ऋषिः', 'latn'), 'ḷa ṟa ṛṣiḥ');
});

test('Telugu: one letter for one letter, Om spelled out, dandas kept', () => {
  assert.equal(transliterate('धर्मक्षेत्रे कुरुक्षेत्रे ॥ १ ॥', 'telu'), 'ధర్మక్షేత్రే కురుక్షేత్రే ॥ ౧ ॥');
  assert.equal(transliterate('ॐ', 'telu'), 'ఓం');
});

test('Tamil: the figure after the vowel sign, ṛ after the consonant, anusvara and visarga', () => {
  assert.equal(transliterate('धर्मक्षेत्रे युयुत्सवः', 'taml'), 'த⁴ர்மக்ஷேத்ரே யுயுத்ஸவஃ');
  assert.equal(transliterate('कृष्णं वन्दे जगद्गुरुम्', 'taml'), 'க்ருஷ்ணம் வந்தே³ ஜக³த்³கு³ரும்');
  assert.equal(transliterate('भक्त्या', 'taml'), 'ப⁴க்த்யா');
});

test('Devanagari, an unknown script and text in other letters come back unchanged', () => {
  assert.equal(transliterate(GITA_1_1, 'deva'), GITA_1_1);
  assert.equal(transliterate(GITA_1_1, 'xx'), GITA_1_1);
  assert.equal(transliterate('Arjuna said, 2.1', 'latn'), 'Arjuna said, 2.1');
});

test('no Devanagari letter in the stored verses is left behind in IAST', async () => {
  const { readFile } = await import('node:fs/promises');
  const graph = JSON.parse(await readFile(new URL('../../docs/graph.json', import.meta.url), 'utf8'));
  for (const n of graph.nodes) {
    if (!n.sa) continue;
    for (const script of ['latn', 'taml']) {
      const out = transliterate(n.sa, script);
      assert.ok(!/[ऀ-ॣ०-ॿ]/.test(out), `${n.id} in ${script}: ${out.match(/[ऀ-ॣ०-ॿ]/)}`);
    }
  }
});
