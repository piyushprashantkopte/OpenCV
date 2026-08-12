'''
user -> file input
ask whether he want:
line ->   take pt1 and pt2 from user
or rectangle -> take pt1 and pt2 from user 
or circle -> take (x,y) and radius from user
or text on img ->  take text and org from user
'''
import cv2

class Draw:
    
    def __init__(self, img_path):
        self.img_path = img_path
        self.image = cv2.imread(img_path)
        if self.image is None:
            raise ValueError(f"Error: Could not load image from '{img_path}'. Please check if the file exists and the path is correct.")
        
    def draw_line(self, pt1, pt2, color=(0, 255, 0), thickness=2):
        cv2.line(self.image, pt1, pt2, color, thickness)
        cv2.imshow('Line Image', self.image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    def draw_rectangle(self, pt1, pt2, color=(0, 255, 0), thickness=2):
        cv2.rectangle(self.image, pt1, pt2, color, thickness)
        cv2.imshow('Rectangle Image', self.image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    def draw_circle(self, center, radius, color=(0, 255, 0), thickness=2):
        cv2.circle(self.image, center, radius, color, thickness)
        cv2.imshow('circle image', self.image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    def draw_text(self, text, org, font=cv2.FONT_HERSHEY_SIMPLEX, font_scale=1, color=(0, 255, 0), thickness=2):
        cv2.putText(self.image, text, org, font, font_scale, color, thickness)
        cv2.imshow('text image', self.image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    def save_image(self):
        # save img by output title by user
        output_title = input('Enter title to save image: ')
        cv2.imwrite(output_title, self.image)
        print("Image saved as:", output_title)
    
    def input(self):
        choice = input("Enter your choice (line/rectangle/circle/text): ")
        if choice == 'line':
            pt1 = tuple(map(int, input("Enter pt1 (x1,y1): ").split(',')))
            pt2 = tuple(map(int, input("Enter pt2 (x2,y2): ").split(',')))
            self.draw_line(pt1, pt2)
        elif choice == 'rectangle':
            pt1 = tuple(map(int, input("Enter pt1 (x1,y1): ").split(',')))
            pt2 = tuple(map(int, input("Enter pt2 (x2,y2): ").split(',')))
            self.draw_rectangle(pt1, pt2)
        elif choice == 'circle':
            center = tuple(map(int, input("Enter center (x,y): ").split(',')))
            radius = int(input("Enter radius: "))
            self.draw_circle(center, radius)
        elif choice == 'text':
            text = input("Enter text: ")
            org = tuple(map(int, input("Enter org (x,y): ").split(',')))
            self.draw_text(text, org)
        else:
            print("Invalid choice")
        
        # Ask user if they want to save the image
        save_choice = input("Do you want to save the image? (yes/no): ")
        if save_choice.lower() == 'yes':
            self.save_image()
            
d = Draw(r"load_display_save\shirt.png")
d.input()