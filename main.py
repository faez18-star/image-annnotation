import cv2 
import matplotlib.pyplot as plt
image_paths="example (2).jpg"
image=cv2.imread(image_paths)
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
height,width,_=image_rgb.shape
rect1_width,rect1_height=150,150
top_left1=(20,20)
bottom_right1=(top_left1[0]+rect1_width,top_left1[1]+rect1_height)
cv2.rectangle(image_rgb,top_left1,bottom_right1,(0,255,255),3)


rect2_width,rect2_height=200,150
top_left2=(width-rect2_width-20,height-rect2_height-20)
bottom_right2=(top_left2[0]+rect2_width,top_left2[1]+rect2_height)
cv2.rectangle(image_rgb,top_left2,bottom_right2,(255,0,255),3)


font=cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(image_rgb,"region1",(top_left1[0],top_left1[1]-10),font,0.7,(0,255,255),2,cv2.LINE_AA)
cv2.putText(image_rgb,"region2",(top_left2[0],top_left2[1]-10),font,0.7,(0,255,255),2,cv2.LINE_AA)
plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.title("an updated image")
plt.axis("off")
plt.show()