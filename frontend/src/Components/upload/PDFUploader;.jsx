import React from 'react';
import { Upload } from 'lucide-react';

const PDFUploader = () => {
  return (
    <div className="uploader-container">
        <h2 className="heading">
          Upload your file to edit and modify <span>here</span>
        </h2>
        <div className="upload-btn ">
          Upload <Upload className="upload-icon" size={20} />
        </div>
        <p className="hint">or drop PDF here</p>
      </div>
  );
};

export default PDFUploader;
