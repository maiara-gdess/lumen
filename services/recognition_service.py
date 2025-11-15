# services/recognition_service.py
# Serviço para reconhecimento de objetos em imagens e fala automática

import cv2
import pyttsx3
from ultralytics import YOLO
import time

class RecognitionService:
    def __init__(self):
        self._model = None
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 160)
        self.engine.setProperty('volume', 1.0)
        # Muda a voz para português (se disponível)
        voices = self.engine.getProperty('voices')
        for v in voices:
            if "brazil" in v.name.lower() or "portuguese" in v.name.lower():
                self.engine.setProperty('voice', v.id)
                break
        self.ultimo_texto_falado = ""
        self.ultima_fala = time.time()

    def _ensure_model(self):
        if self._model is None:
            try:
                self._model = YOLO("yolov8n.pt")
            except Exception as exc:
                raise RuntimeError(
                    "Erro ao carregar o modelo YOLO. Execute 'pip install ultralytics'."
                ) from exc

    def falar(self, texto):
        """Converte texto em fala (sem repetir a mesma frase em sequência)."""
        agora = time.time()
        # evita repetir se for o mesmo texto em menos de 3 segundos
        if texto != self.ultimo_texto_falado or (agora - self.ultima_fala) > 3:
            print(f"🔊 Falando: {texto}")
            self.engine.say(texto)
            self.engine.runAndWait()
            self.ultimo_texto_falado = texto
            self.ultima_fala = agora

    def recognize_objects_in_frame(self, frame, conf_threshold=0.35):
        """Retorna lista de detecções no formato: [{label, conf, bbox:(x1,y1,x2,y2)}]"""
        self._ensure_model()
        results = self._model.predict(frame, conf=conf_threshold, verbose=False)
        out = []
        if not results:
            return out
        r = results[0]
        names = getattr(r, "names", None) or getattr(self._model, "names", None) or {}
        if r.boxes is None:
            return out
        for box in r.boxes:
            cls_idx = int(box.cls[0].item())
            conf = float(box.conf[0].item())
            x1, y1, x2, y2 = [int(v) for v in box.xyxy[0].tolist()]
            if isinstance(names, dict):
                label = names.get(cls_idx, str(cls_idx))
            elif isinstance(names, (list, tuple)) and 0 <= cls_idx < len(names):
                label = names[cls_idx]
            else:
                label = str(cls_idx)
            out.append({"label": label, "conf": conf, "bbox": (x1, y1, x2, y2)})
        return out

    def processar_camera(self):
        """Abre a câmera, reconhece objetos e fala todos os detectados."""
        self._ensure_model()
        cap = cv2.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            deteccoes = self.recognize_objects_in_frame(frame)

            # Lista de labels únicos no frame
            objetos_detectados = list({d["label"] for d in deteccoes})
            if objetos_detectados:
                texto_para_falar = ", ".join(objetos_detectados)
                self.falar(texto_para_falar)

            # Desenha as detecções na tela
            for d in deteccoes:
                x1, y1, x2, y2 = d["bbox"]
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, d["label"], (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

            cv2.imshow("Reconhecimento com voz automática", frame)

            if cv2.waitKey(1) & 0xFF == 27:  # ESC para sair
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    svc = RecognitionService()
    svc.processar_camera()
