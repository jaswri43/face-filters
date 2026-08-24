from PIL import Image, ImageEnhance
import cv2
import pathlib
import os
import keyboard
import time
import math

#filters
def DefaultFilter():
    #scales filter image to fit face
    filter = filter_img.resize((facewidth, faceheight))
    filter = filter.rotate(angle)
    #pastes filter image on face
    frame_img.paste(filter, (facex, facey), mask = filter)

def FakerFilter():
    filter = filter_img.resize((facewidth, int(faceheight * 1.2)))
    filter = filter.rotate(angle)
    frame_img.paste(filter, (facex, facey - int(faceheight / 6)), mask = filter)

def OliviaFilter():
    filter = filter_img.resize((facewidth, int(faceheight * 1.3)))
    filter = filter.rotate(angle)
    frame_img.paste(filter, (facex, facey - int(faceheight / 4)), mask = filter)

def MarioFilter():
    filter = filter_img.resize((facewidth, int(faceheight / 1.25)))
    frame_img.paste(filter, (facex, facey - int(faceheight / 1.75)), mask = filter)

def GlassesFilter():
    filter = filter_img.resize((int(facewidth * 1), int(faceheight * 1)))
    filter = filter.rotate(angle)
    frame_img.paste(filter, (facex, int(facey - faceheight / 12)), mask = filter)

def LebronFilter(hasSmile):
    filter = filter_img.resize((int(facewidth * 0.9), int(faceheight * 1.3)))
    filter = filter.rotate(angle)
    if(hasSmile):
        enhancer = ImageEnhance.Brightness(filter)
        filter = enhancer.enhance(10.0)
    frame_img.paste(filter, (int(facex + 0.05 * facewidth), facey - int(faceheight / 5)), mask = filter)
    hasSmile = False

def HeartFilter():
    index = 0
    for w in eyewidths:
        filter = filter_img.resize((int(w * 1.2), int(w * 1.2)))
        frame_img.paste(filter, (facex + eyeXs[index], facey + eyeYs[index]), mask = filter)
        index += 1

#getting paths to reference images
face_cascade_path = pathlib.Path(cv2.__file__).parent.absolute() / "data/haarcascade_frontalface_default.xml"
eye_cascade_path = pathlib.Path(cv2.__file__).parent.absolute() / "data/haarcascade_eye.xml"
mouth_cascade_path = pathlib.Path(cv2.__file__).parent.absolute() / "data/haarcascade_smile.xml"

#defining reference images as cascade classifiers
face_clf = cv2.CascadeClassifier(str(face_cascade_path))
eye_clf = cv2.CascadeClassifier(str(eye_cascade_path))
mouth_clf = cv2.CascadeClassifier(str(mouth_cascade_path))

#video input
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

#defining filter images as Image objects
default = Image.open("images/empty.png")
mario = Image.open("images/mariohat.png")
olivia = Image.open("images/olivia.png")
faker = Image.open("images/smallfaker.png")
glasses = Image.open("images/glasses.png")
lebron = Image.open("images/lebron.png")
heart = Image.open("images/heart.png")

#filter rotating logic
index = 0
filters = [default, faker, olivia, mario, glasses, lebron, heart]
filter_img = default
angle = 0

#main loop
while True:

    #rotates through current filter
    if keyboard.is_pressed('e'):
        index += 1
        if index >= len(filters):
            index = 0
        filter_img = filters[index]
        time.sleep(0.15) #sleep to prevent multiple presses in a row

    #stores video input
    _, frame = camera.read()
    frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #returns array of rectangles where faces are detected
    faces = face_clf.detectMultiScale(
        gray,
        scaleFactor = 1.1,
        minNeighbors = 5,
        minSize = (100, 100),
        flags = cv2.CASCADE_SCALE_IMAGE
    )

    #converting cv2 frame to Image so it can have filter put on
    cv2.imwrite("frame.jpg", frame)
    frame_img = Image.open("frame.jpg")

    #face logic
    for (x, y, width, height) in faces:
        facex = x
        facey = y
        facewidth = width
        faceheight = height
        #minimum eye and mouth sizes
        minEyeSize = height // 6
        minMouthSize = height // 7
        #creating seperate image of only detected face area
        roi_gray = gray[y:y+height, x:x+width]
        roi_gray = cv2.equalizeHist(roi_gray)
        roi_color = frame[y:y+height, x:x+width]
        #detecting eyes and mouth
        eyes = eye_clf.detectMultiScale(roi_gray, minNeighbors = 5, minSize = (minEyeSize, minEyeSize))
        mouth = mouth_clf.detectMultiScale(roi_gray, minNeighbors = 10, minSize = (minMouthSize, minMouthSize))
        #variables for storing eye and mouth information
        eyeXs = []
        eyeYs = []
        eyewidths = []
        hasSmile = False
        #eye logic
        for (x, y, width, height) in eyes:
            if y < minEyeSize * 2:
                #updating eye information
                eyeXs.append(x)
                eyeYs.append(y)
                eyewidths.append(width)
                #calculating rotation
                if len(eyeXs) == 2:
                    deltaX = eyeXs[0] - eyeXs[1]
                    deltaY = eyeYs[0] - eyeYs[1]
                    angle = math.atan(deltaY/deltaX) * (180 / math.pi) * -1
        #mouth logic
        for (x, y, width, height) in mouth:
            if y > minEyeSize * 2:
                hasSmile = True

        #picking filter
        if index == 1:
            FakerFilter()
        elif index == 2:
            OliviaFilter()
        elif index == 3:
            MarioFilter()
        elif index == 4:
            GlassesFilter()
        elif index == 5:
            LebronFilter(hasSmile)
        elif index == 6:
            HeartFilter()
        else:
            DefaultFilter()

        #turns the Image picture back into cv2 so it can be displayed
        frame_img.save("filtered_frame.jpg")
        frame = cv2.imread("filtered_frame.jpg")

    #display filtered image
    cv2.imshow("Faces", frame)

    #quit program if press q
    if cv2.waitKey(1) == ord("q"):
        break

#closes window and deletes data
camera.release()
cv2.destroyAllWindows()
frame_img.close()
os.remove("filtered_frame.jpg", dir_fd = None)
os.remove("frame.jpg", dir_fd = None)
