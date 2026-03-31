const lista = [15, 45, 23, 10, 42]

console.log("Primeiro numero: ", lista[0])
console.log("Ultimo numero", [lista.length - 1])

let soma = 0
for (let i = 0; i < lista.length; i++){
    soma += lista[i]    
}
console.log("Soma de todos: ", soma)

