param(
    [ValidateSet("1","3")]
    [string]$Threads = "1"
)

Write-Host "Запуск теста"

if (Test-Path ".venv\Scripts\Activate.ps1"){
    & .venv\Scripts\Activate.ps1
} else {
    Write-Host "окружение не найдено"
    exit 1
}

switch ($Threads) {
    "1" {
        Write-Host "1 поток"
        pytest D4/tests -v --alluredir=allure-results
    }
    "3" {
        Write-Host "3 потока"
        pytest D4/tests -v -n 3 --alluredir=allure-results
    }
}

Write-Host "ТЕСТЫ ЗАВЕРШЕНЫ"