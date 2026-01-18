import cvzone
import cv2  #thu viện chính lấy camera
import numpy as np
import random
#theo dõi bàn tay 
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)  #chọn camera, nếu nhiều thì chọn tham số 
cap.set(3, 1280) #chiều rộng
cap.set(4, 720) #chiều cao

#theo dõi tay
detector = HandDetector(detectionCon=0.8, maxHands=1)

class SnakeGameClass:
    def __init__(self, pathFood):
        self.points = []  #danh sách các điểm
        self.lengths = []  #khoảng cách giữa các điểm 
        self.currentLength = 0  #độ dài
        self.allowedLength = 200  #độ dài tối đa
        self.previousHead = 0,0  #tọa độ cái đầu

        #ảnh đồ ăn
        self.imgFood = cv2.imread(pathFood, cv2.IMREAD_UNCHANGED) #tách nền ảnh
        self.hFood, self.wFood, _ = self.imgFood.shape
        self.foodPoint = 1,1 #tọa độ hiện food

        self.randomFoodLocation() 

        self.score = 0

        self.gameOver = False

    
    def randomFoodLocation(self):
        self.foodPoint = random.randint(100, 1000), random.randint(100, 600)


    def update(self, imgMain, currentHead):

        if self.gameOver:
            cvzone.putTextRect(imgMain, "Game Over", [300,400], scale=7, thickness=5, offset=20)
            cvzone.putTextRect(imgMain, f"Your score:{self.score}", [300,550], scale=7, thickness=5, offset=20)

        else:
            px, py = self.previousHead  #tọa độ trước đó
            cx, cy = currentHead  #tọa độ hiện tại
            
            self.points.append([cx, cy])
            distance = ((px-cx)**2 + (py-cy)**2)**0.5  #tính kc giữa 2 tọa độ 
            self.lengths.append(distance)
            self.currentLength += distance
            self.previousHead = cx, cy  #cập nhật tọa độ trước đó

            #giảm chiều dài snake
            if self.currentLength > self.allowedLength:
                for i, length in enumerate(self.lengths):
                    self.currentLength -= length
                    self.lengths.pop(i)
                    self.points.pop(i)
                    if self.currentLength < self.allowedLength:
                        break 

            #snake eat food
            rx, ry = self.foodPoint
            if rx-self.wFood//2 <cx< rx+self.wFood//2 and ry-self.hFood//2 <cy< ry+self.hFood//2:
                self.randomFoodLocation()
                self.allowedLength += 40
                self.score += 1 
            
            #Draw snake
            if self.points:
                for i, point in enumerate(self.points):
                    if i != 0:
                        cv2.line(imgMain, self.points[i-1], self.points[i], (0,0,255), 20)
                #vẽ hình tròn tại  -  ngón trỏ     - bk -   màu        - viền
                cv2.circle(imgMain, self.points[-1], 20, (200, 0, 200), cv2.FILLED)    

            #Draw food
            #xóa phông
            imgMain = cvzone.overlayPNG(imgMain, self.imgFood, (rx-self.wFood, ry-self.hFood)) #đưa vật thể vào trung tâm
            cvzone.putTextRect(imgMain, f"Score:{self.score}", [50,80], scale=3, thickness=3, offset=10)


            #nếu snake chạm vào đuôi
            pts = np.array(self.points[:-2], np.int32) #trừ 2 cái đầu và chuyển dạng 32bit
            pts = pts.reshape((-1, 1, 2))
            cv2.polylines(imgMain, [pts], False, (0,200,0), 3)
            minDist = cv2.pointPolygonTest(pts, (cx,cy), True)

            if -1 <=minDist<= 1:
                self.gameOver = True 
                self.points = []  #danh sách các điểm
                self.lengths = []  #khoảng cách giữa các điểm 
                self.currentLength = 0  #độ dài
                self.allowedLength = 200  #độ dài tối đa
                self.previousHead = 0,0  #tọa độ cái đầu
                self.randomFoodLocation()


        return imgMain

game = SnakeGameClass("donut.png")

while True:
    #Đọc khung hình sucess trả về T/F
    success, img = cap.read() 
    #Nếu ko có thì ảnh sẽ bị lật 
    img = cv2.flip(img,1)
    #phát hiện bàn tay
    hands, img = detector.findHands(img, flipType=False)  #ko lật kiểu tay
    
    
    if hands:
        #bàn tay[0] dc phát hiện đầu tiên, lmlist: láy tọa độ
        lmlist = hands[0]['lmList']
        #số 8 ngón trỏ. [0:2] dạng 2D
        pointIndex = lmlist[8][0:2]  
        img = game.update(img, pointIndex)

    
    #Hiển thị khung hình tên "Image"
    cv2.imshow("Image", img)
    #đợi 1 mili giây khi có 1 phím bấm thì thoát
    key = cv2.waitKey(1)
    if key == ord('r'):
        game.gameOver = False