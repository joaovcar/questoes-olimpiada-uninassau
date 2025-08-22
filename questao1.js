var input = require('fs').readFileSync('./dev/stdin', 'utf8');
var lines = input.split('\n');

let idadeEmDias = parseInt(lines[0])

const anoEmDias = 365
const mesEmDias = 30

let ano = 0
let mes = 0
let dia = 0

while (idadeEmDias > 0) {
    if (idadeEmDias >= anoEmDias) {
        ano++
        idadeEmDias -= anoEmDias
    } else if (idadeEmDias >= mesEmDias) {
        mes++
        idadeEmDias -= mesEmDias
    } else {
        dia++
        idadeEmDias -= 1
    }
}

console.log(`${ano} ano(s)\n${mes} mes(es)\n${dia} dia(s)`)
