import React, { useState } from 'react';
import { Download, Share, Save, X} from 'lucide-react';
import Eraser from "../../assets/eraser.svg"
import Plus from "../../assets/add.svg"
import Autodetect from "../../assets/autodetect.svg"
import create_text from "../../assets/create_text.svg"
import Delete from "../../assets/delete.svg"
import Magnify from "../../assets/magnify.svg"
import Minify from "../../assets/minify.png"
import Undo from "../../assets/undo.svg"
import Loader from "../../assets/loader.svg"
import Crop from "../../assets/crop.svg"
import Screenshot from "../../assets/screenshot.svg"
import heroImg from "../../assets/hero.png"


const PDFEditor = () => {
  const [currentPage, setCurrentPage] = useState(1);

    return (
        <div className="pdf-editor">
            <header className="header">
                <div className="title">PDF Editor</div>
                <div className="actions">
                    <button className="btn-secondary"><Download size={18} /> Download</button>
                    <button className="btn-secondary"><Share size={18} /> Share</button>
                    <button className="btn-primary"><Save size={18} /> Save</button>
                </div>
            </header>
            <main className="main-content">
                <aside className="sidebar">
                    <button className="close-sidebar"><X size={18} /></button>
                    <div className="page-thumbnails">
                        {[...Array(7)].map((_, index) => (
                            <div key={index} className={`thumbnail ${currentPage === index + 1 ? 'active' : ''}`}
                                onClick={() => setCurrentPage(index + 1)}>
                                <img src={heroImg}/> {index + 1}
                            </div>
                        ))}
                    </div>
                </aside>
                <section className="editor-area">
                    <div className='toolbar-box'>
                    <div className="toolbar">
                        <button className="tool-btn"> <img src={Plus}/> Add Text</button>
                        <button className="tool-btn"> <img src={Autodetect}/>Auto Detect</button>
                        <button className="tool-btn"> <img src={Eraser}/> Whiteout</button>
                        <button className="tool-btn"> <img src={Crop}/>Take Screenshot</button>
                        <button className="tool-btn"> <img src={Screenshot}/> Process Screenshot</button>
                        <button className="tool-btn"> <img src={Undo}/> Undo</button>
                    </div>
                    </div>

                    <div className="pdf-content">
                        <div className="left-tools">
                            <button className="tool-btn"><img src={create_text}/> </button>
                            <button className="tool-btn"><img src={Delete}/> </button>
                            <button className="tool-btn"><img src={Loader}/> </button>
                            <button className="tool-btn"><img src={Magnify}/> </button>
                            <button className="tool-btn"><img src={Magnify}/> </button>

                        </div>
                        <div className="pdf-page">
                            <div className="pdf-placeholder">PDF Content Here</div>
                        </div>
                    </div>
                </section>
            </main>
        </div>
    );
};

export default PDFEditor;
