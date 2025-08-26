# BLiblioteca numpy: é uma biblioteca que oferece estruturas de dados não nativas do python com suporte
# numpy oferece desempenho e ferramentas superiores ã biblioteca padrão
# o numpy trabalha comom a idea de vetores (arrays), conhecidos como ndarrays
# Com a diferença q ndarrays só trabalha com dados do mesmo tipo que lembram muito as listas do python
# por trabalhar com um só tipo de dado, o ndarray tem um desempenho muito melhor se comparado com listas
import time

import numpy



ndarray1 = numpy.zeros(100000)
print(f' 1- Conteúdo da Lista: {ndarray1}, o tamanho: {len(ndarray1)}')
ndarray1 = numpy.ones(100000)
print(f' 1- Conteúdo da Lista: {ndarray1}, o tamanho: {len(ndarray1)}')
ndarray1 = numpy.linspace(10,1000,1000)
print(f' 1- Conteúdo da Lista: {ndarray1}, o tamanho: {len(ndarray1)}')


# Comparar desempenho

start_time = time.time()
lista = [0] * 1000000000
end_time = time.time()
elapsed_time = end_time - start_time
print(f'A criação de listas de 1 bilhão de elementos levou: {elapsed_time}')

start_time = time.time()
ndarray = numpy.zeros(1000000000)
end_time = time.time()
elapsed_time = end_time - start_time
print(f'A criação de um ndarray de 1 bilhão de elementos levou: {elapsed_time}')

# Fazer ainda melhor de definir o tipo de dado

start_time = time.time()
ndarray_uint8 = numpy.zeros(1000000000, dtype = 'uint8')
end_time = time.time()
elapsed_time = end_time - start_time
print(f'A criação de um ndarray de 1 bilhão de elementos em int de 8 não sinalizado levou: {elapsed_time}')

# Criar vetores, matrizes e tensores

rng = numpy.random.default_rng()
vetor = rng.random(4)
print(f'Array de 1 dimensão (VETOR) randômico:\n{vetor}\n')
matriz = rng.random([4, 4])
print(f'Array de 1 dimensão (MATRIZ) randômico:\n{matriz}\n')
tensor = rng.random([4, 4, 4])
print(f'Array de 1 dimensão (TENSOR) randômico:\n{tensor}\n')

# Ordenar esses vetores

rng = numpy.random.default_rng()
matriz = rng.random([4, 4])
m_coluna = rng.sort(matriz, axis=0)
m_linha = numpy.sort(matriz, axis=1)
m_col_lin = numpy.sort(m_linha, axis=0)
print(f'Ordenação dento coluna:\n{m_coluna}')
print(f'Ordenação dentro linha:\n{m_linha}')
print(f'Ordenação dentro coluna e linha:\n{m_col_lin}')

# ndarrays representados por gráfico
a = 3/4
b = 2/4
c = 1/4
vetor_a = numpy.linspace(10, 1000, 100)
vetor_b = numpy.linspace(10, 3000, 100)
vetor_c = numpy.linspace(10, 8000, 100)

print(vetor_a)
print(vetor_b)
print(vetor_c)

# Numpy tem métodos bem diretos de como salvar um arquivo no formato .txt
numpy.savetxt('vetor_a.txt', vetor_a, fmt='%f', delimiter=';')
numpy.savetxt('vetor_b.txt', vetor_b, fmt='%f', delimiter=';')
numpy.savetxt('vetor_c.txt', vetor_c, fmt='%f', delimiter=';')

# Plotar gráficos

import plotly.express

array_a = numpy.loadtxt('vetor_a.txt', dtype=numpy.float64, delimiter=';')
array_b = numpy.loadtxt('vetor_b.txt', dtype=numpy.float64, delimiter=';')
array_c = numpy.loadtxt('vetor_c.txt', dtype=numpy.float64, delimiter=';')
print(array_a)

array_abc = numpy.vstack([array_a, array_b, array_c])
print(array_abc)
array_abc = array_abc.transpose()
print(array_abc)
fig = plotly.express.line(array_abc)
fig.show()