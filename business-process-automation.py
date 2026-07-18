import pywhatkit as kit
import pyautogui
import time
import os

numbers = [
    "+91 88065 *****" ]

message = """ Message to send """

images = [#Path to the images you want to send
]


pdfs = [#Path to the PDFs you want to send
]

ATTACH_BUTTON = (584, 818)
DOCUMENT_BUTTON = (571, 435)

for number in numbers:

    try:

        print("==============================")
        print("Processing:", number)
        print("==============================")
   	# --------------------------
        # Send Text
        # --------------------------

        kit.sendwhatmsg_instantly(
            phone_no=number,
            message=message,
            wait_time=30,
            tab_close=False
        )

        print("✅ Text sent")

        time.sleep(5)


        # ==============================
        # SEND IMAGES
        # ==============================

        for image in images:

            if os.path.exists(image):

                print("Sending image:", image)

                kit.sendwhats_image(
                    receiver=number,
                    img_path=image,
                    wait_time=20,
                    tab_close=False
                )

                print("✅ Image sent")

                time.sleep(10)

            else:
                print("❌ Image not found:", image)


        # ==============================
        # SEND PDFs
        # ==============================

        for pdf in pdfs:

            if os.path.exists(pdf):

                print("Sending PDF:", pdf)

                pyautogui.click(
                    ATTACH_BUTTON[0],
                    ATTACH_BUTTON[1]
                )

                time.sleep(3)

                pyautogui.click(
                    DOCUMENT_BUTTON[0],
                    DOCUMENT_BUTTON[1]
                )

                time.sleep(3)

                pyautogui.write(
                    pdf,
                    interval=0.02
                )

                time.sleep(2)

                pyautogui.press("enter")

                time.sleep(5)

                pyautogui.press("enter")

                time.sleep(10)

                print("✅ PDF sent")

            else:
                print("❌ PDF not found:", pdf)   
    
        print("Completed:", number)


    except Exception as e:

        print("Error:", e)