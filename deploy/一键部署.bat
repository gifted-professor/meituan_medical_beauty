@echo off
chcp 65001 >nul
title 美团医美系统 - 一键部署脚本
echo ============================================
echo   美团医美数据可视化系统 - 一键部署
echo ============================================
echo.

:: ========== 检查管理员权限 ==========
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [错误] 请右键此脚本，选择"以管理员身份运行"！
    pause
    exit /b 1
)

:: ========== 定义路径 ==========
set DEPLOY_DIR=%~dp0
set MYSQL_ZIP=%DEPLOY_DIR%mysql-9.2.0-winx64.zip
set PYTHON_EXE=%DEPLOY_DIR%python-3.12.9-amd64.exe
set MYSQL_DIR=C:\mysql-9.2.0-winx64
:: 项目目录是 deploy 的上一级
set PROJECT_DIR=%DEPLOY_DIR%..\

:: ========== 第1步：安装 Python ==========
echo [1/6] 检查 Python ...
python --version >nul 2>&1
if %errorLevel% equ 0 (
    echo       Python 已安装，跳过。
) else (
    if not exist "%PYTHON_EXE%" (
        echo [错误] 找不到 Python 安装包：%PYTHON_EXE%
        echo        请将 python-3.12.9-amd64.exe 放到本脚本同目录下。
        pause
        exit /b 1
    )
    echo       正在安装 Python 3.12.9 ...
    "%PYTHON_EXE%" /quiet InstallAllUsers=1 PrependPath=1 Include_pip=1
    if %errorLevel% neq 0 (
        echo [错误] Python 安装失败！请手动双击安装包安装，记得勾选 Add to PATH。
        pause
        exit /b 1
    )
    echo       Python 安装完成。
)
echo.

:: 刷新 PATH（使当前窗口能找到 python）
set "PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312;C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\Scripts;C:\Program Files\Python312;C:\Program Files\Python312\Scripts;%PATH%"

:: 确保 pip 可用
python -m ensurepip --upgrade >nul 2>&1

:: ========== 第2步：安装 MySQL ==========
echo [2/6] 检查 MySQL ...
if exist "%MYSQL_DIR%\bin\mysqld.exe" (
    echo       MySQL 已安装，跳过解压。
) else (
    if not exist "%MYSQL_ZIP%" (
        echo [错误] 找不到 MySQL 安装包：%MYSQL_ZIP%
        echo        请将 mysql-9.2.0-winx64.zip 放到本脚本同目录下。
        pause
        exit /b 1
    )
    echo       正在解压 MySQL ...
    powershell -Command "Expand-Archive -Path '%MYSQL_ZIP%' -DestinationPath 'C:\' -Force"
    echo       MySQL 解压完成。
)
echo.

:: ========== 第3步：初始化 MySQL ==========
echo [3/6] 初始化 MySQL ...
if exist "%MYSQL_DIR%\data\mysql" (
    echo       MySQL 数据目录已存在，跳过初始化。
) else (
    :: 创建配置文件
    (
        echo [mysqld]
        echo basedir=C:/mysql-9.2.0-winx64
        echo datadir=C:/mysql-9.2.0-winx64/data
        echo port=3306
        echo character-set-server=utf8mb4
        echo collation-server=utf8mb4_unicode_ci
        echo.
        echo [client]
        echo default-character-set=utf8mb4
    ) > "%MYSQL_DIR%\my.ini"

    mkdir "%MYSQL_DIR%\data" 2>nul
    echo       正在初始化数据库 ...
    "%MYSQL_DIR%\bin\mysqld" --defaults-file="%MYSQL_DIR%\my.ini" --initialize-insecure --console 2>&1
    echo       MySQL 初始化完成。
)
echo.

:: ========== 第4步：启动 MySQL 服务 ==========
echo [4/6] 启动 MySQL 服务 ...
sc query MySQL >nul 2>&1
if %errorLevel% neq 0 (
    "%MYSQL_DIR%\bin\mysqld" --install MySQL --defaults-file="%MYSQL_DIR%\my.ini"
)
net start MySQL 2>nul
echo       MySQL 服务已启动。
echo.

:: ========== 第5步：创建数据库 & 初始化表 ==========
echo [5/6] 创建数据库 ...
"%MYSQL_DIR%\bin\mysql" -u root -e "CREATE DATABASE IF NOT EXISTS meituan_medical_beauty CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
if %errorLevel% neq 0 (
    echo [错误] 数据库创建失败，请检查 MySQL 是否正常运行。
    pause
    exit /b 1
)
echo       数据库 meituan_medical_beauty 创建成功。
echo.

:: ========== 第6步：安装 Python 依赖 ==========
echo [6/6] 安装 Python 依赖包 ...
pip install -r "%PROJECT_DIR%requirements.txt" -i https://pypi.tuna.tsinghua.edu.cn/simple --quiet
if %errorLevel% neq 0 (
    echo [警告] 部分依赖安装失败，尝试不使用镜像源重试 ...
    pip install -r "%PROJECT_DIR%requirements.txt" --quiet
)
echo       Python 依赖安装完成。
echo.

:: ========== 初始化数据库表 ==========
echo [额外] 初始化数据库表和导入数据 ...
python "%PROJECT_DIR%init_db.py"
echo.

:: ========== 完成 ==========
echo ============================================
echo   部署完成！
echo ============================================
echo.
echo   访问地址：http://localhost:5001
echo   管理员账号：admin
echo   管理员密码：admin123
echo.
echo   启动项目命令：
echo     cd %PROJECT_DIR%
echo     python app.py
echo.
echo ============================================
echo.

set /p START_NOW="是否立即启动项目？(Y/N): "
if /i "%START_NOW%"=="Y" (
    echo 正在启动项目 ...
    cd /d "%PROJECT_DIR%"
    python app.py
)

pause
