# responsavel pela deteccao em tempo real usando a webcam
import cv2
import platform
import os
import sys

# Ajusta o caminho para importar services corretamente
_script_dir = os.path.dirname(os.path.abspath(__file__))
_project_root = os.path.dirname(_script_dir)
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

# Import relativo ou absoluto conforme disponível
try:
    from services.recognition_service import RecognitionService
except ImportError:
    # Fallback: import direto se estiver na mesma pasta
    from recognition_service import RecognitionService


def draw_detections(frame, detections):
    for det in detections:
        x1, y1, x2, y2 = det["bbox"]
        label = det["label"]
        conf = det["conf"]
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 165, 255), 2)
        text = f"{label} {conf:.2f}"
        (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        y = max(y1, th + 10)
        cv2.rectangle(frame, (x1, y - th - 10), (x1 + tw + 6, y), (0, 165, 255), -1)
        cv2.putText(frame, text, (x1 + 3, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)


def _open_capture(index: int) -> cv2.VideoCapture:
    # Em Windows, usar DirectShow costuma resolver problemas de abertura
    if platform.system() == "Windows":
        cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
    else:
        cap = cv2.VideoCapture(index)
    return cap


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Detecção em tempo real com YOLOv8")
    parser.add_argument("--camera", type=int, default=0, help="Índice da câmera. Use -1 para auto (tentar 0..5)")
    parser.add_argument("--conf", type=float, default=0.35, help="Limiar de confiança")
    parser.add_argument("--width", type=int, default=0, help="Largura desejada (0 mantém padrão)")
    parser.add_argument("--height", type=int, default=0, help="Altura desejada (0 mantém padrão)")
    args = parser.parse_args()

    if args.camera >= 0:
        cap = _open_capture(args.camera)
        if not cap.isOpened():
            raise SystemExit(f"Não foi possível abrir a câmera no índice {args.camera}. Tente outro índice ou use --camera -1 para auto.")
    else:
        cap = None
        for idx in range(0, 6):
            tmp = _open_capture(idx)
            if tmp.isOpened():
                cap = tmp
                print(f"Usando câmera no índice {idx}")
                break
        if cap is None:
            raise SystemExit("Nenhuma câmera encontrada nos índices 0..5. Verifique permissões e se outra aplicação está usando a webcam.")

    if args.width > 0:
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    if args.height > 0:
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)

    recognizer = RecognitionService()

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            detections = recognizer.recognize_objects_in_frame(frame, conf_threshold=args.conf)
            draw_detections(frame, detections)

            cv2.imshow("Lumen - Detecção em tempo real (Q/ESC para sair)", frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (27, ord('q'), ord('Q')):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()




