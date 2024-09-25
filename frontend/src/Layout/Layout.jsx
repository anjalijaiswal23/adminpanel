import React, { useState } from 'react';
import { Outlet } from 'react-router-dom';
import Sidebar from '../Components/Sidebar/Sidebar';

function Layout() {
  const [sidebar, setSidebar] = useState(false);

  const showSidebar = () => setSidebar(!sidebar);

  return (
    <div>
      <Sidebar sidebar={sidebar} showSidebar={showSidebar} />
      <div className={`${!sidebar ? 'main-parent-collapsed' : 'app-wraper'}`}>
        <Outlet />
      </div>
    </div>
  );
}

export default Layout;
