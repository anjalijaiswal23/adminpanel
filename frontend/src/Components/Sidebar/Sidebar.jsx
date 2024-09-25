import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faUpload, faBars } from '@fortawesome/free-solid-svg-icons'; 
import { SidebarData } from './SidebarData';
 
import SubMenu from './Submenu';
const Sidebar = () => {
  const [sidebar, setSidebar] = useState(false);

  const showSidebar = () => setSidebar(!sidebar);

  return (
    <>
        <div className="navbar">
          <Link to="#" className="nav-icon">
          <FontAwesomeIcon icon={faBars} onClick={showSidebar} />
          </Link>
        </div>
        <nav className={sidebar ? 'sidebar-nav active' : 'sidebar-nav'}>
          <div className="sidebar-wrap">
            <Link to="#" className="nav-icon">
            <FontAwesomeIcon icon={faBars} onClick={showSidebar} />
            </Link>
            {SidebarData.map((item, index) => {
              return <SubMenu item={item} key={index} />;
            })}
          </div>
        </nav>
    </>
  );
};

export default Sidebar;
