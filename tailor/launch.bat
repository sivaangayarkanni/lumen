@echo off
echo ========================================
echo UV Printing Control System - Launcher
echo ========================================
echo.
echo Select your interface:
echo.
echo 1. Enhanced Dashboard (8 agents + full monitoring)
echo 2. Udify Orchestrator (cloud + local hybrid)
echo 3. Original Dashboard (5 agents)
echo 4. Test All Enhanced Agents
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Launching Enhanced Dashboard...
    streamlit run app_enhanced.py
) else if "%choice%"=="2" (
    echo.
    echo Launching Udify Orchestrator...
    streamlit run app_udify.py
) else if "%choice%"=="3" (
    echo.
    echo Launching Original Dashboard...
    streamlit run app.py
) else if "%choice%"=="4" (
    echo.
    echo Testing all 8 enhanced agents...
    python test_all_enhanced_agents.py
    pause
) else if "%choice%"=="5" (
    echo.
    echo Goodbye!
    exit
) else (
    echo.
    echo Invalid choice. Please run again.
    pause
)
