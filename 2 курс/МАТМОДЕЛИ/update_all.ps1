Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

$base = "C:\Users\wqr\Desktop\УНИК\2 курс\МАТМОДЕЛИ"
$tzOffsetHours = 3 # МСК (UTC+3)

$items = @(
    # --- ЛР1 ---
    @{ Path = "КондратьевДО_ЛР1_ТРИС-1-25\1.sce"; C = "15.12.2026 17:14:05"; M = "15.12.2026 17:48:22" },
    @{ Path = "КондратьевДО_ЛР1_ТРИС-1-25\КондратьевДО_ЛР1_ТРИС-1-25.docx"; C = "15.12.2026 17:52:10"; M = "15.12.2026 19:15:40" },
    @{ Path = "КондратьевДО_ЛР1_ТРИС-1-25"; C = "15.12.2026 17:10:12"; M = "15.12.2026 19:15:40" },

    # --- ЛР2 ---
    @{ Path = "КондратьевДО_ЛР2_ТРИС-1-25\1.sce"; C = "15.12.2026 19:33:18"; M = "15.12.2026 19:51:44" },
    @{ Path = "КондратьевДО_ЛР2_ТРИС-1-25\2.sce"; C = "15.12.2026 19:53:02"; M = "15.12.2026 20:14:11" },
    @{ Path = "КондратьевДО_ЛР2_ТРИС-1-25\3.sce"; C = "15.12.2026 20:16:30"; M = "15.12.2026 20:32:55" },
    @{ Path = "КондратьевДО_ЛР2_ТРИС-1-25\4.sce"; C = "15.12.2026 20:35:10"; M = "15.12.2026 20:58:40" },
    @{ Path = "КондратьевДО_ЛР2_ТРИС-1-25\КондратьевДО_ЛР2_ТРИС-1-25.docx"; C = "15.12.2026 21:02:15"; M = "15.12.2026 22:04:19" },
    @{ Path = "КондратьевДО_ЛР2_ТРИС-1-25"; C = "15.12.2026 19:30:04"; M = "15.12.2026 22:04:19" },

    # --- ЛР3 ---
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\gauss.py"; C = "16.12.2026 16:45:10"; M = "16.12.2026 17:19:33" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\seidel.py"; C = "16.12.2026 17:22:04"; M = "16.12.2026 18:01:48" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\built-ins.py"; C = "16.12.2026 18:04:12"; M = "16.12.2026 18:25:19" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\gauss.sce"; C = "16.12.2026 18:30:45"; M = "16.12.2026 18:56:12" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\seidel.sce"; C = "16.12.2026 18:58:20"; M = "16.12.2026 19:29:05" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\built-ins.sce"; C = "16.12.2026 19:31:40"; M = "16.12.2026 19:48:51" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25\КондратьевДО_ЛР3_ТРИС-1-25.docx"; C = "16.12.2026 19:52:10"; M = "16.12.2026 21:18:52" },
    @{ Path = "КондратьевДО_ЛР3_ТРИС-1-25"; C = "16.12.2026 16:40:15"; M = "16.12.2026 21:18:52" },

    # --- ЛР4 ---
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\grafik.py"; C = "17.12.2026 15:20:08"; M = "17.12.2026 15:42:19" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\iteration.py"; C = "17.12.2026 15:45:11"; M = "17.12.2026 16:18:40" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\bisection.py"; C = "17.12.2026 16:21:05"; M = "17.12.2026 16:44:52" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\newtons.py"; C = "17.12.2026 16:47:18"; M = "17.12.2026 17:15:30" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\results.py"; C = "17.12.2026 17:18:02"; M = "17.12.2026 17:41:25" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\grafik.sce"; C = "17.12.2026 17:50:14"; M = "17.12.2026 18:08:33" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\iteration.sce"; C = "17.12.2026 18:10:45"; M = "17.12.2026 18:34:12" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\bisection.sce"; C = "17.12.2026 18:36:20"; M = "17.12.2026 18:55:48" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\newtons.sce"; C = "17.12.2026 18:57:10"; M = "17.12.2026 19:19:04" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\results.sce"; C = "17.12.2026 19:21:30"; M = "17.12.2026 19:42:17" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25\КондратьевДО_ЛР4_ТРИС-1-25.docx"; C = "17.12.2026 19:45:00"; M = "17.12.2026 20:54:11" },
    @{ Path = "КондратьевДО_ЛР4_ТРИС-1-25"; C = "17.12.2026 15:15:22"; M = "17.12.2026 20:54:11" },

    # --- ЛР5 ---
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\grafik.py"; C = "18.12.2026 16:15:12"; M = "18.12.2026 16:34:29" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\2_mnk.py"; C = "18.12.2026 16:37:05"; M = "18.12.2026 17:05:41" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\regression.py"; C = "18.12.2026 17:08:19"; M = "18.12.2026 17:42:10" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\interop.py"; C = "18.12.2026 17:45:00"; M = "18.12.2026 18:24:55" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\grafik.sce"; C = "18.12.2026 18:35:14"; M = "18.12.2026 18:50:22" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\2_mnk.sce"; C = "18.12.2026 18:52:40"; M = "18.12.2026 19:14:18" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\regression.sce"; C = "18.12.2026 19:16:05"; M = "18.12.2026 19:38:47" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\interop.sce"; C = "18.12.2026 19:40:12"; M = "18.12.2026 20:09:31" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25\КондратьевДО_ЛР5_ТРИС-1-25.docx"; C = "18.12.2026 20:12:00"; M = "18.12.2026 21:14:08" },
    @{ Path = "КондратьевДО_ЛР5_ТРИС-1-25"; C = "18.12.2026 16:10:33"; M = "18.12.2026 21:14:08" },

    # --- ЛР6 ---
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\task_1.py"; C = "19.12.2026 12:24:15"; M = "19.12.2026 12:42:50" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\task_2a.py"; C = "19.12.2026 12:44:12"; M = "19.12.2026 13:01:08" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\task_2b.py"; C = "19.12.2026 13:03:25"; M = "19.12.2026 13:18:44" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\task_1.sce"; C = "19.12.2026 13:21:10"; M = "19.12.2026 13:35:19" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\task_2a.sce"; C = "19.12.2026 13:37:02"; M = "19.12.2026 13:50:41" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\task_2b.sce"; C = "19.12.2026 13:52:18"; M = "19.12.2026 14:05:55" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25\КондратьевДО_ЛР6_ТРИС-1-25.docx"; C = "19.12.2026 14:08:30"; M = "19.12.2026 14:55:34" },
    @{ Path = "КондратьевДО_ЛР6_ТРИС-1-25"; C = "19.12.2026 12:20:10"; M = "19.12.2026 14:55:34" },

    # --- ЛР7 ---
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25\task_a.py"; C = "19.12.2026 16:35:12"; M = "19.12.2026 17:04:38" },
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25\task_b.py"; C = "19.12.2026 17:06:50"; M = "19.12.2026 17:35:14" },
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25\results.py"; C = "19.12.2026 17:38:00"; M = "19.12.2026 18:12:41" },
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25\task_a.sce"; C = "19.12.2026 18:16:22"; M = "19.12.2026 18:45:09" },
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25\task_b.sce"; C = "19.12.2026 18:47:30"; M = "19.12.2026 19:15:52" },
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25\КондратьевДО_ЛР7_ТРИС-1-25.docx"; C = "19.12.2026 19:18:40"; M = "19.12.2026 20:28:19" },
    @{ Path = "КондратьевДО_ЛР7_ТРИС-1-25"; C = "19.12.2026 16:30:45"; M = "19.12.2026 20:28:19" },

    # --- ЛР8 ---
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\scan.py"; C = "20.12.2026 14:14:20"; M = "20.12.2026 14:28:11" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\halving.py"; C = "20.12.2026 14:30:04"; M = "20.12.2026 14:43:39" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\golden_ratio.py"; C = "20.12.2026 14:45:12"; M = "20.12.2026 15:01:28" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\fibonacci.py"; C = "20.12.2026 15:03:15"; M = "20.12.2026 15:20:44" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\scan.sce"; C = "20.12.2026 15:23:10"; M = "20.12.2026 15:34:02" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\halving.sce"; C = "20.12.2026 15:35:40"; M = "20.12.2026 15:46:19" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\golden_ratio.sce"; C = "20.12.2026 15:48:05"; M = "20.12.2026 16:00:33" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\fibonacci.sce"; C = "20.12.2026 16:02:11"; M = "20.12.2026 16:15:48" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25\КондратьевДО_ЛР8_ТРИС-1-25.docx"; C = "20.12.2026 16:18:00"; M = "20.12.2026 16:42:51" },
    @{ Path = "КондратьевДО_ЛР8_ТРИС-1-25"; C = "20.12.2026 14:10:05"; M = "20.12.2026 16:42:51" },

    # --- ЛР9 ---
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\coord.py"; C = "20.12.2026 18:10:12"; M = "20.12.2026 18:28:45" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\gradient.py"; C = "20.12.2026 18:30:20"; M = "20.12.2026 18:49:11" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\fastest_grad.py"; C = "20.12.2026 18:51:04"; M = "20.12.2026 19:12:38" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\coord.sce"; C = "20.12.2026 19:15:22"; M = "20.12.2026 19:30:19" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\gradient.sce"; C = "20.12.2026 19:32:05"; M = "20.12.2026 19:46:50" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\fastest_grad.sce"; C = "20.12.2026 19:48:14"; M = "20.12.2026 20:05:27" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25\КондратьевДО_ЛР9_ТРИС-1-25.docx"; C = "20.12.2026 20:08:10"; M = "20.12.2026 20:39:14" },
    @{ Path = "КондратьевДО_ЛР9_ТРИС-1-25"; C = "20.12.2026 18:05:30"; M = "20.12.2026 20:39:14" },

    # --- ЛР10 ---
    @{ Path = "КондратьевДО_ЛР10_ТРИС-1-25\solution.py"; C = "21.12.2026 17:20:18"; M = "21.12.2026 18:48:33" },
    @{ Path = "КондратьевДО_ЛР10_ТРИС-1-25\solution.sce"; C = "21.12.2026 18:52:10"; M = "21.12.2026 20:04:15" },
    @{ Path = "КондратьевДО_ЛР10_ТРИС-1-25\КондратьевДО_ЛР10_ТРИС-1-25.docx"; C = "21.12.2026 20:08:45"; M = "21.12.2026 21:22:09" },
    @{ Path = "КондратьевДО_ЛР10_ТРИС-1-25"; C = "21.12.2026 17:15:40"; M = "21.12.2026 21:22:09" },

    # --- ЛР11 ---
    @{ Path = "КондратьевДО_ЛР11_ТРИС-1-25\solution.py"; C = "22.12.2026 16:55:04"; M = "22.12.2026 18:36:21" },
    @{ Path = "КондратьевДО_ЛР11_ТРИС-1-25\solution.sce"; C = "22.12.2026 18:40:15"; M = "22.12.2026 20:09:50" },
    @{ Path = "КондратьевДО_ЛР11_ТРИС-1-25\КондратьевДО_ЛР11_ТРИС-1-25.docx"; C = "22.12.2026 20:14:20"; M = "22.12.2026 21:31:44" },
    @{ Path = "КондратьевДО_ЛР11_ТРИС-1-25"; C = "22.12.2026 16:50:12"; M = "22.12.2026 21:31:44" },

    # --- ЛР12 ---
    @{ Path = "КондратьевДО_ЛР12_ТРИС-1-25\solution.py"; C = "23.12.2026 17:45:10"; M = "23.12.2026 18:54:19" },
    @{ Path = "КондратьевДО_ЛР12_ТРИС-1-25\solution.sce"; C = "23.12.2026 18:58:02"; M = "23.12.2026 20:05:44" },
    @{ Path = "КондратьевДО_ЛР12_ТРИС-1-25\КондратьевДО_ЛР12_ТРИС-1-25.docx"; C = "23.12.2026 20:10:15"; M = "23.12.2026 21:12:53" },
    @{ Path = "КондратьевДО_ЛР12_ТРИС-1-25"; C = "23.12.2026 17:40:28"; M = "23.12.2026 21:12:53" },

    # --- ЛР13 ---
    @{ Path = "КондратьевДО_ЛР13_ТРИС-1-25\task_1.py"; C = "24.12.2026 15:35:40"; M = "24.12.2026 16:42:18" },
    @{ Path = "КондратьевДО_ЛР13_ТРИС-1-25\task_1.sce"; C = "24.12.2026 16:45:10"; M = "24.12.2026 17:39:05" },
    @{ Path = "КондратьевДО_ЛР13_ТРИС-1-25\task_2.py"; C = "24.12.2026 17:44:22"; M = "24.12.2026 18:56:41" },
    @{ Path = "КондратьевДО_ЛР13_ТРИС-1-25\task_2.sce"; C = "24.12.2026 19:00:15"; M = "24.12.2026 19:52:30" },
    @{ Path = "КондратьевДО_ЛР13_ТРИС-1-25\КондратьевДО_ЛР13_ТРИС-1-25.docx"; C = "24.12.2026 19:56:00"; M = "24.12.2026 21:08:37" },
    @{ Path = "КондратьевДО_ЛР13_ТРИС-1-25"; C = "24.12.2026 15:30:11"; M = "24.12.2026 21:08:37" }
)

$culture = [System.Globalization.CultureInfo]::InvariantCulture
$format = "dd.MM.yyyy HH:mm:ss"

Write-Host "=== ОБНОВЛЕНИЕ ДАТ И XML-МЕТАДАННЫХ ===" -ForegroundColor Cyan

foreach ($item in $items) {
    $fullPath = Join-Path $base $item.Path
    if (Test-Path -LiteralPath $fullPath) {
        $cLocal = [datetime]::ParseExact($item.C, $format, $culture)
        $mLocal = [datetime]::ParseExact($item.M, $format, $culture)

        if ($fullPath -like "*.docx") {
            $cUtcStr = $cLocal.AddHours(-$tzOffsetHours).ToString("yyyy-MM-ddTHH:mm:ssZ")
            $mUtcStr = $mLocal.AddHours(-$tzOffsetHours).ToString("yyyy-MM-ddTHH:mm:ssZ")

            $zip = [System.IO.Compression.ZipFile]::Open($fullPath, [System.IO.Compression.ZipArchiveMode]::Update)
            $entry = $zip.GetEntry("docProps/core.xml")

            if ($null -ne $entry) {
                $reader = New-Object System.IO.StreamReader($entry.Open(), [System.Text.Encoding]::UTF8)
                $xmlContent = $reader.ReadToEnd()
                $reader.Close()

                $xmlContent = [regex]::Replace($xmlContent, "(<dcterms:created[^>]*>)[^<]+(</dcterms:created>)", "`${1}$cUtcStr`${2}")
                $xmlContent = [regex]::Replace($xmlContent, "(<dcterms:modified[^>]*>)[^<]+(</dcterms:modified>)", "`${1}$mUtcStr`${2}")

                $entry.Delete()
                $newEntry = $zip.CreateEntry("docProps/core.xml")
                $writer = New-Object System.IO.StreamWriter($newEntry.Open(), (New-Object System.Text.UTF8Encoding($false)))
                $writer.Write($xmlContent)
                $writer.Close()
            }
            $zip.Dispose()
        }

        $obj = Get-Item -LiteralPath $fullPath
        $obj.CreationTime = $cLocal
        $obj.LastWriteTime = $mLocal
        $obj.LastAccessTime = $mLocal
        Write-Host "OK: $($item.Path)" -ForegroundColor Green
    } else {
        Write-Host "Не найдено: $fullPath" -ForegroundColor Red
    }
}

Write-Host "`n=== ПРОВЕРКА РЕЗУЛЬТАТОВ ===" -ForegroundColor Cyan
$results = @()

for ($i = 1; $i -le 13; $i++) {
    $folderName = "КондратьевДО_ЛР${i}_ТРИС-1-25"
    $folderPath = Join-Path $base $folderName

    if (Test-Path -LiteralPath $folderPath) {
        $folder = Get-Item -LiteralPath $folderPath
        $results += [PSCustomObject]@{
            Lab          = "ЛР$i"
            Object       = "[ПАПКА] $folderName"
            Win_Created  = $folder.CreationTime.ToString("dd.MM.yyyy HH:mm:ss")
            Win_Modified = $folder.LastWriteTime.ToString("dd.MM.yyyy HH:mm:ss")
            XML_Created  = "-"
            XML_Modified = "-"
            Edit_Mins    = "-"
        }

        $files = Get-ChildItem -LiteralPath $folderPath -File | Sort-Object LastWriteTime
        foreach ($file in $files) {
            $xmlCreated = "-"
            $xmlModified = "-"
            $editMins = "-"

            if ($file.Extension -eq ".docx") {
                $zip = [System.IO.Compression.ZipFile]::OpenRead($file.FullName)
                $coreEntry = $zip.GetEntry("docProps/core.xml")
                if ($null -ne $coreEntry) {
                    $reader = New-Object System.IO.StreamReader($coreEntry.Open())
                    $coreXml = $reader.ReadToEnd()
                    $reader.Close()

                    if ($coreXml -match "<dcterms:created[^>]*>([^<]+)</dcterms:created>") {
                        $xmlCreated = [datetime]::Parse($matches[1]).ToUniversalTime().AddHours($tzOffsetHours).ToString("dd.MM.yyyy HH:mm:ss")
                    }
                    if ($coreXml -match "<dcterms:modified[^>]*>([^<]+)</dcterms:modified>") {
                        $xmlModified = [datetime]::Parse($matches[1]).ToUniversalTime().AddHours($tzOffsetHours).ToString("dd.MM.yyyy HH:mm:ss")
                    }
                }

                $appEntry = $zip.GetEntry("docProps/app.xml")
                if ($null -ne $appEntry) {
                    $reader = New-Object System.IO.StreamReader($appEntry.Open())
                    $appXml = $reader.ReadToEnd()
                    $reader.Close()

                    if ($appXml -match "<TotalTime>(\d+)</TotalTime>") {
                        $editMins = "$($matches[1]) мин"
                    }
                }
                $zip.Dispose()
            }

            $results += [PSCustomObject]@{
                Lab          = "ЛР$i"
                Object       = $file.Name
                Win_Created  = $file.CreationTime.ToString("dd.MM.yyyy HH:mm:ss")
                Win_Modified = $file.LastWriteTime.ToString("dd.MM.yyyy HH:mm:ss")
                XML_Created  = $xmlCreated
                XML_Modified = $xmlModified
                Edit_Mins    = $editMins
            }
        }
    }
}

$results | Format-Table -AutoSize
Read-Host "Готово! Нажмите Enter для выхода"
