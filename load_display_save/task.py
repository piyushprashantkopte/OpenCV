'''
1. load img
2. convert to gray scale
3. show     -> user input -> show
4. save     -> save -> output name by user
'''
import cv2

def task1(img_path, title_display, output_title):
    # load the img
    img_path = input("Enter image path: ")
    image = cv2.imread(img_path)
    
    if image is not None:
        # convert to gray scale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # show img with input tile by user
        title_display = input('Enter title to display image: ')
        cv2.imshow(title_display, gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        # save img by output title by user
        output_title = input('Enter title to save image: ')
        cv2.imwrite(output_title, gray)
        print("Image saved as:", output_title)
    else:
        print('Image could not load')
        

task1(r"E:\OpenCV\shirt.png", 'Gray Img', 'convert2gray.png')