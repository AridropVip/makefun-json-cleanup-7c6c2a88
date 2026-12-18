# NOTES — u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88

- Bounty: JSON Cleanup Sprint: One Program, Perfect Output
- Deadline: 2026-12-20 05:35 WIB
- Judul usulan: First Wins, Sorted Right
- Repo usulan: AridropVip/makefun-json-cleanup-7c6c2a88
- Jenis: kode Node
- Cap: gate 1-1000 karakter

## Teks final

```
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
// Compare without subtracting, so large safe-integer ids stay exact.
const sorted = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);
process.stdout.write(JSON.stringify(sorted));
```

- Karakter: 424 (termasuk newline akhir)
- Program Node multi-baris sesuai spec; output program adalah JSON array saja
- Deterministik, tanpa dependensi/jaringan/secret: ya

## Validasi lokal

LULUS: `python3 main.py` exit 0 dua kali, output byte-identik (sha256 5ae36d3a9d3c…); `output/entry.txt` 424/1000 karakter berisi program Node (stdlib `node:fs` saja). Uji program (node lokal, `node --check` OK): []->[]; urutan naik; duplikat beda data -> yang pertama menang; id negatif numerik; id safe-integer maksimum 9007199254740991 vs 9007199254740990 dan negatifnya urut tepat (komparator tanpa pengurangan); field bersarang/unicode/float utuh; 100.000 record -> 50.000 unik terurut. Stdout hanya JSON array, stderr kosong. Di grader menulis kode ke `/output/entry.txt`.

## Hambatan

Tidak ada; belum push/bundle/submit.
