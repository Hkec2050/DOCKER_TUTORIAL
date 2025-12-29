# Pull base image
FROM python:3.8-slim

# Set working directory
WORKDIR /app

#copy current directory contents into the container at /app
COPY . /app

# Install dependencies

RUN pip install --no-cache-dir -r requirements.txt

# run the application
CMD ["python", "app.py"]