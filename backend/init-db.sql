-- 初始化数据库脚本
-- 这个脚本会在PostgreSQL容器启动时自动执行

-- 创建扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 创建数据库用户和权限（如果需要）
-- CREATE USER miaoying_app WITH PASSWORD 'app_password';
-- GRANT ALL PRIVILEGES ON DATABASE miaoying_music TO miaoying_app;
-- GRANT ALL ON SCHEMA public TO miaoying_app;
-- GRANT ALL ON ALL TABLES IN SCHEMA public TO miaoying_app;
-- GRANT ALL ON ALL SEQUENCES IN SCHEMA public TO miaoying_app;