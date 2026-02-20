so this is how the story goes,

I being eager to learn Yawascript found a book on libgen but I being lazy and incompetant didn't want to go through the whole book and all the code 

and this is what I though as I read through the first few pages 

> _I realized that unless there is a problem there is nothing to be gained. No excitement or fun to be had. All progress stops so I think I need to find one and work on it. Even the book that I am reading right now can be treated as a problem because it is boring and generic JavaScript programming so I need to finish it up quickly. Hmmm.... so how about this ? I go through each page collect all the code and run all the code automatically then I don't have to do anything by myself, hehehehehe_

So I first extracted all the images from the pdf file using PyMuPdf and then saves all the images, used pytesseract to extract all the text from it which was all garbled up and contained weird unicode. Wrote everything that was extracted to a single file and threw everything into Claude with the prompt

    now this is a task suited to you. which is to create individual files from all these codes that can be run independently

It gave me a zip folder which I added to this project that contained all the .html files from the book which can be used directly to run rather than going through each and every page of the book. 
