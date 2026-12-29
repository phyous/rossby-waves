"""Reproduce the four radius examples on the Rossby Waves website.

Run python3 demo/reproduce.py from the repository root. Requires a C++17
compiler with signed 128-bit integers. The paper's source stays unchanged.
"""
import csv
import io
import pathlib
import subprocess
import tempfile

here = pathlib.Path(__file__).resolve().parent
research = here.parent / 'research'
# Use exactly the paper's interval search. Only the main function changes.
body, sep, _ = (research / 'fast.cpp').read_text().partition('int main()')
assert sep
with tempfile.TemporaryDirectory() as tmp:
    source = pathlib.Path(tmp) / 'radii.cpp'
    program = pathlib.Path(tmp) / 'radii'
    source.write_text(body + """
int main(){
    for (I x : {16,32,64,256,1024}) sweep(1024, x, false);
}
""")
    subprocess.run(['c++', '-O3', '-std=c++17', source, '-o', program], check=True)
    rows = csv.reader(io.StringIO(subprocess.check_output([program], text=True)))
    counts = {int(row[1]):int(row[2]) for row in rows}

# The extra x=32 row and the x=1024 row overlap the archived paper data.
with (research / 'intervals.csv').open() as f:
    reference = {int(r['x']):int(r['trios']) for r in csv.DictReader(f) if r['L']=='1024'}
for x in (32,1024):
    assert counts[x] == reference[x]

# The relative radius limit is sqrt(16/x) in a fixed catalogue, L=1024.
with (here / 'counts.csv').open() as f:
    saved = list(csv.DictReader(f))
assert len(saved) == 4
for i,row in enumerate(saved):
    x = 16*4**i
    assert int(row['L']) == 1024 and int(row['x']) == x
    assert float(row['relative_radius_limit']) == 0.5**i
    assert int(row['trios']) == counts[x]
    print(row['relative_radius_limit'], counts[x], 'estimate', round(.020058895 * 1024**4 / x))
