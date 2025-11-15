# services/camera_service.py
import cv2

class CameraService:
    def __init__(self):
        self.camera = cv2.VideoCapture(0)

    def capture_image(self, path="captured.jpg"):
        ret, frame = self.camera.read()
        if ret:
            cv2.imwrite(path, frame)
            return path
        raise Exception("Erro ao capturar imagem")

    def release(self):
        self.camera.release()

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CameraService CLI")
    parser.add_argument("--out", default="captured.jpg", help=" caminho do arquivo de saída ")
    args = parser.parse_args()

    service = CameraService()
    try:
        path = service.capture_image(args.out)
        print(f"Imagem capturada em: {path}")
    finally:
        service.release()