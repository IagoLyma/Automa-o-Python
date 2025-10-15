from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get('https://automatizado.netlify.app/')

time.sleep(1)

nome = driver.find_element(By.NAME, "nome")
nome.send_keys("Iago Lima Farias")

time.sleep(1)

email = driver.find_element(By.NAME, "email")
email.send_keys("iagolyma2@gmail.com")

time.sleep(1)

telefone = driver.find_element(By.NAME, "telefone")
telefone.send_keys("(19) 99244-4408")

time.sleep(1)

nascimento = driver.find_element(By.NAME, "nascimento")
nascimento.send_keys("14092005")

time.sleep(1)

cpf = driver.find_element(By.NAME, "cpf")
cpf.send_keys("054.656.876-97")

time.sleep(1)

cep = driver.find_element(By.NAME, "cep")
cep.send_keys("13058-850")

time.sleep(1)

endereco = driver.find_element(By.NAME, "endereco")
endereco.send_keys("Caminho de Servidão H 1538, Chacara")

time.sleep(1)

cidade = driver.find_element(By.NAME, "cidade")
cidade.send_keys("Campinas")

time.sleep(1)

estado = driver.find_element(By.NAME, "estado")
estado.send_keys("SP")

time.sleep(1)

observacoes = driver.find_element(By.NAME, "observacoes")
observacoes.send_keys("Gosto de franjudas")

time.sleep(1)

botao_submit = driver.find_element(By.XPATH, "//button[@type='submit']")
botao_submit.click() 

time.sleep(20)