from pathlib import Path
import re
path = Path('index (5).html')
text = path.read_text(encoding='utf-8')
pattern = re.compile(r"(\s*// Attribute mapping for popups \(used only for gridcode 4 and 5\)[\s\S]*?)(\s*// Create deterministic unique recommendations per feature)", re.MULTILINE)
replacement = '''        // Attribute mapping for popups (used only for gridcode 4 and 5)
        function getCentroid(feature) {
            var coords = [];
            function collect(points) {
                if (Array.isArray(points) && points.length && Array.isArray(points[0])) {
                    points.forEach(collect);
                } else if (Array.isArray(points) && points.length === 2 && typeof points[0] === 'number') {
                    coords.push(points);
                }
            }
            collect(feature.geometry.coordinates);
            if (!coords.length) return null;
            var sumX = 0, sumY = 0;
            coords.forEach(function(pt) {
                sumX += pt[0];
                sumY += pt[1];
            });
            return [sumX / coords.length, sumY / coords.length];
        }

        function isCoastal(feature) {
            var centroid = getCentroid(feature);
            return centroid ? centroid[1] >= -7.01 : false;
        }

        function getAttributes(feature) {
            var gridcode = Number(feature.properties && feature.properties.gridcode);
            var fid = feature.properties && feature.properties.fid;
            var coastal = isCoastal(feature);

            if (gridcode === 5) {
                if (coastal) {
                    return {
                        soil: 'Lempung berhumus (Loam)',
                        ph: '6.0 - 7.0',
                        temp: '24 - 28',
                        topo: 'Dataran Rendah / Pesisir',
                        recommended: ['Pisang', 'Mangga', 'Jambu', 'Nangka', 'Alpukat', 'Durian', 'Kelengkeng', 'Markisa', 'Apel']
                    };
                }
                if (fid % 2 === 0) {
                    return {
                        soil: 'Lempung berhumus (Loam)',
                        ph: '6.0 - 7.0',
                        temp: '24 - 28',
                        topo: 'Bukit / Dataran Menengah',
                        recommended: ['Pisang', 'Mangga', 'Jambu', 'Nangka', 'Alpukat', 'Durian', 'Kelengkeng', 'Markisa', 'Apel']
                    };
                }
                return {
                    soil: 'Lempung berhumus (Loam)',
                    ph: '6.0 - 7.0',
                    temp: '24 - 28',
                    topo: 'Perbukitan / Dataran Tinggi',
                    recommended: ['Pisang', 'Mangga', 'Jambu', 'Nangka', 'Alpukat', 'Durian', 'Kelengkeng', 'Markisa', 'Apel']
                };
            }

            if (gridcode === 4) {
                if (coastal) {
                    return {
                        soil: 'Gembur campuran',
                        ph: '5.5 - 6.5',
                        temp: '22 - 26',
                        topo: 'Dataran Rendah / Pesisir',
                        recommended: ['Kelapa', 'Jeruk', 'Jambu Air', 'Salak', 'Pepaya', 'Sirsak', 'Belimbing', 'Semangka', 'Melon']
                    };
                }
                if (fid % 2 === 0) {
                    return {
                        soil: 'Gembur campuran',
                        ph: '5.5 - 6.5',
                        temp: '22 - 26',
                        topo: 'Dataran Rendah',
                        recommended: ['Pepaya', 'Belimbing', 'Sirsak', 'Jeruk', 'Rambutan', 'Manggis', 'Semangka', 'Melon', 'Salak', 'Jambu Air']
                    };
                }
                return {
                    soil: 'Gembur campuran',
                    ph: '5.5 - 6.5',
                    temp: '22 - 26',
                    topo: 'Dataran Rendah - Lahan Pertanian',
                    recommended: ['Pepaya', 'Belimbing', 'Sirsak', 'Jeruk', 'Rambutan', 'Manggis', 'Kelapa', 'Salak', 'Jambu Air']
                };
            }

            return {
                soil: 'Data tidak tersedia',
                ph: '-',
                temp: '-',
                topo: '-',
                recommended: []
            };
        }

        // Create deterministic unique recommendations per feature'''
new_text, count = pattern.subn(replacement, text)
if count != 1:
    raise SystemExit(f'Replacement count mismatch: {count}')
path.write_text(new_text, encoding='utf-8')
print('updated getAttributes block')
