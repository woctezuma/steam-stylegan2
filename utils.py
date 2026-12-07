import os
import subprocess


def check_gpu():
    result = subprocess.run(['nvidia-smi', '-L'], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError('No GPU detected. Enable GPU runtime in Colab: Runtime > Change runtime type > GPU.')
    return result.stdout.strip()


def setup_tensorflow_1x():
    get_ipython().run_line_magic('tensorflow_version', '1.x')


def clone_stylegan2_repo(repo_url='https://github.com/NVlabs/stylegan2.git', branch=None, dest='/content/stylegan2'):
    os.chdir('/content/')
    subprocess.run(['rm', '-rf', dest])
    subprocess.run(['git', 'clone', repo_url])
    if branch:
        subprocess.run(['git', '-C', dest, 'checkout', branch])
    return dest


def clone_stylegan2_fork():
    return clone_stylegan2_repo(
        repo_url='https://github.com/woctezuma/stylegan2.git',
        branch='google-colab-save-every-tick',
    )


def mount_google_drive():
    import colab_transfer
    colab_transfer.mount_google_drive()
    colab_path = colab_transfer.get_path_to_home_of_local_machine()
    drive_path = colab_transfer.get_path_to_home_of_google_drive()
    return colab_path, drive_path


def install_colab_transfer():
    subprocess.run(['pip', 'install', 'Google-Colab-Transfer'], check=True)


def copy_folder_from_drive(folder_name, colab_path, drive_path, source_drive=True):
    import colab_transfer
    if source_drive:
        colab_transfer.copy_folder(folder_name, source=drive_path, destination=colab_path)
    else:
        colab_transfer.copy_folder(folder_name, source=colab_path, destination=drive_path)


def copy_file_from_drive(file_name, subfolder, colab_path, drive_path):
    import colab_transfer
    colab_transfer.copy_file(
        file_name=file_name,
        source=drive_path + subfolder,
        destination=colab_path,
    )


def concatenate_images(image_1, image_2):
    import PIL.Image
    w1, h1 = image_1.shape[0:2]
    w2, h2 = image_2.shape[0:2]
    assert h1 == h2, f'Image heights differ: {h1} vs {h2}'
    canvas = PIL.Image.new('RGBA', (w1 + w2, h1), 'white')
    canvas.paste(PIL.Image.fromarray(image_1), (0, 0))
    canvas.paste(PIL.Image.fromarray(image_2), (w1, 0))
    return canvas


def unzip_dataset(zip_name='256x256.zip', dest='/content/'):
    subprocess.run(['unzip', '-o', zip_name, '-d', dest], check=True)


def prepare_dataset_tool(src_dir, dst_dir):
    subprocess.run([
        'python', 'stylegan2/dataset_tool.py', 'create_from_images', src_dir, dst_dir
    ], check=True)
