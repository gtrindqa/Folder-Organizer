import os
import shutil

# 1. Determina o caminho da pasta Downloads do usuário
# os.path.expanduser("~") retorna o caminho do diretório do usuário (ex: C:\Users\NomeDoUsuario)
user_home = os.path.expanduser("~")
# os.path.join constrói o caminho correto para 'Downloads'
downloads_folder_path = os.path.join(user_home, 'Downloads')

print(f"Organizando a pasta: {downloads_folder_path}")

# 2. Itera sobre os arquivos na pasta Downloads
for file in os.listdir(downloads_folder_path):
    # Ignora subpastas para evitar tentar movê-las e ignorar o próprio script (se por acaso estiver lá)
    if os.path.isdir(os.path.join(downloads_folder_path, file)):
        continue
    
    # Ignora o arquivo .DS_Store (comum em Mac, mas boa prática)
    if file == '.DS_Store':
        continue

    # Obtém a extensão do arquivo
    filename, file_extension = os.path.splitext(file)
    
    # Remove o ponto (.) da extensão, ou usa "sem_extensao" se não houver extensão
    if file_extension:
        file_extension = file_extension[1:].upper()
    else:
        file_extension = "SEM_EXTENSAO"
    
    # 3. Define o caminho da pasta de destino (Ex: C:\Users\...\Downloads\PDF)
    # Sempre usamos os.path.join para construir caminhos corretamente em diferentes SOs
    folder_to_organize_file = os.path.join(downloads_folder_path, file_extension)

    # 4. Cria a pasta de destino se ela não existir
    if not os.path.isdir(folder_to_organize_file):
        # O parâmetro exist_ok=True evita erros caso a pasta seja criada por outro processo 
        # e o 'makedirs' garante a criação de pastas aninhadas, se necessário.
        os.makedirs(folder_to_organize_file, exist_ok=True)
        print(f"  -> Nova pasta criada: {file_extension}")

    # 5. Move o arquivo para a pasta de destino
    source_path = os.path.join(downloads_folder_path, file)
    destination_path = os.path.join(folder_to_organize_file, file)
    
    try:
        shutil.move(source_path, destination_path)
        print(f"  Movido: {file} -> /{file_extension}")
    except Exception as e:
        print(f"  ERRO ao mover {file}: {e}")

print("\nOrganização concluída!")