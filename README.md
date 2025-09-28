# Image ETL Pipeline with Object Detection

## Overview
This project is a **production-ready image ETL pipeline** that:
- Reads all images from a folder (including subfolders)
- Detects objects using **YOLOv8**
- Saves structured object metadata to **MongoDB**
- Saves annotated images with bounding boxes
- Fully automated — no manual polygon selection needed

This project demonstrates **data engineering**, **ML integration**, and **ETL workflows**.

---

## Features
- Batch processing of images from any folder
- Automatic full-image ROI (no manual clicks)
- MongoDB insertion for structured data storage
- Annotated image output in `outputs/`
- Recursive processing for folders and subfolders
- Professional GitHub-ready structure with `.gitignore`, `README.md`, and MIT license

---

## Prerequisites
- Python 3.10+  
- MongoDB installed locally and running (default port 27017)  
- Required Python packages (see `requirements.txt`)  

---

## Setup Instructions

### 1 Clone the Repository
```bash
git clone <your-repo-url>
cd image-etl-pipeline

### 2 Create and Activate Virtual Environment (Optional but Recommended)
Create and Activate Virtual Environment (Optional but Recommended)
python -m venv .venv
.venv\Scripts\activate       # Windows
pip install -r requirements.txt

### 3 Set Up MongoDB
Install MongoDB locally. 
Create a test database and collection using create_db.py
Run the script: python create_db.py

### 4 Prepare Image Folder
Create a folder anywhere on your computer containing images (supported formats: .jpg, .jpeg, .png).

## Image files
Input the folder path containing desired images when prompted. 
 - Copy path to designated folder, or singular image

### 5 Run the Pipeline
Run main script: python main.py

### 6 Verify Results
MongoDB Compass
Open image_etl.objects collection
You should see all detected objects with structured data