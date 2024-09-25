import React from 'react';
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faHome, faFileAlt, faCartPlus, faUsers, faQuestionCircle, faArrowDown, faArrowUp } from '@fortawesome/free-solid-svg-icons';

export const SidebarData = [
  {
    title: 'MyTeam',
    path: '/team',
    icon: <FontAwesomeIcon icon={faHome} />,
    // iconClosed: <FontAwesomeIcon icon={faArrowDown} />,
    // iconOpened: <FontAwesomeIcon icon={faArrowUp} />,
    // subNav: [
    //   {
    //     title: 'Invite',
    //     path: '/invite',
    //     icon: <FontAwesomeIcon icon={faFileAlt} />
    //   },
    // ]
  },
  {
    title: 'View History',
    path: '/view_history',
    icon: <FontAwesomeIcon icon={faFileAlt} />,
  },
  {
    title: 'My Documents',
    path: '/upload',
    icon: <FontAwesomeIcon icon={faCartPlus} />
  },
 
];
