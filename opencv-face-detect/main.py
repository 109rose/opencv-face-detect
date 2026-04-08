import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'D:\Program Files\Tesseract-OCR\tesseract.exe'

cap = cv2.VideoCapture(0)

print("程序已启动！")
print("把字母放到绿色框里")
print("按 'q' 退出")

while True:
    ret, frame = cap.read()
    if not ret:
        print("无法获取画面")
        break

    # 取中间区域识别
    roi = frame[100:300, 100:300]
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

    # 识别字母
    config = r'--oem 3 --psm 10 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    letter = pytesseract.image_to_string(gray, config=config).strip()

    # 显示结果
    cv2.rectangle(frame, (100, 100), (300, 300), (0, 255, 0), 2)
    cv2.putText(frame, f'Letter: {letter}', (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow('Letter Recognition', frame)

    # 按q退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("程序已退出")