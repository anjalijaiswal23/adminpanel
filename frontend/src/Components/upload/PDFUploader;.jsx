import React from 'react';
import { Button, Container } from 'react-bootstrap';
import { Upload } from 'lucide-react';

const PDFUploader = () => {
  return (
    <div className="uploader-container">
      <div className="text-center">
        <h2 className="heading">
          Upload your file to edit and modify <span>here</span>
        </h2>
        <div className="upload-btn" size="lg">
          Upload <Upload className="upload-icon" size={20} />
        </div>
        <p className="hint">or drop PDF here</p>
      </div>
    </div>
  );
};

export default PDFUploader;
