# mysql_schema.py
from configs import config

# Query to create the database if it doesn't exist
CREATE_DB_QUERY = f"CREATE DATABASE IF NOT EXISTS {config.MYSQL_DATABASE};"

# Query to create the `users` table if it doesn't exist
CREATE_USERS_TABLE_QUERY = """
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT NOT NULL AUTO_INCREMENT,
    `uuid` VARCHAR(36) NOT NULL,
    `email` VARCHAR(255) NOT NULL,
    `password` VARCHAR(255) DEFAULT NULL,
    `first_name` VARCHAR(255) DEFAULT NULL,
    `last_name` VARCHAR(255) DEFAULT NULL,
    `role` ENUM('ADMIN', 'USER') DEFAULT 'USER',
    `created_at` BIGINT DEFAULT NULL,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uuid` (`uuid`),
    UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
"""

# Query to create the `invitations` table if it doesn't exist
CREATE_INVITATIONS_TABLE_QUERY = """
CREATE TABLE IF NOT EXISTS `invitations` (
    `id` INT NOT NULL AUTO_INCREMENT,
    `email` VARCHAR(255) NOT NULL,
    `first_name` VARCHAR(255) DEFAULT NULL,
    `last_name` VARCHAR(255) DEFAULT NULL,
    `role` ENUM('ADMIN', 'USER') DEFAULT 'USER',
    `token` VARCHAR(255) NOT NULL,
    `expires_at` BIGINT NOT NULL,
    `created_at` BIGINT DEFAULT NULL,
    `created_by` INT DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `created_by` (`created_by`),
    CONSTRAINT `invitations_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
"""

# Query to insert the default admin user if not already present
INSERT_ADMIN_QUERY = """
INSERT INTO `users` (`created_at`, `email`, `first_name`, `last_name`, `password`, `role`, `uuid`) 
VALUES (%s, %s, %s, %s, %s, %s, %s);
"""