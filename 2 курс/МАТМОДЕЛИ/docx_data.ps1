Add-Type -AssemblyName System.IO.Compression.FileSystem

$base = "C:\Users\wqr\Desktop\УНИК\2 курс\МАТМОДЕЛИ"
$tzOffsetHours = 3 # МСК (UTC+3)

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
                try {
                    $zip = [System.IO.Compression.ZipFile]::OpenRead($file.FullName)
                    
                    $coreEntry = $zip.GetEntry("docProps/core.xml")
                    if ($null -ne $coreEntry) {
                        $reader = New-Object System.IO.StreamReader($coreEntry.Open())
                        $coreXml = $reader.ReadToEnd()
                        $reader.Close()

                        if ($coreXml -match "<dcterms:created[^>]*>([^<]+)</dcterms:created>") {
                            $dtC = [datetime]::Parse($matches[1]).ToUniversalTime().AddHours($tzOffsetHours)
                            $xmlCreated = $dtC.ToString("dd.MM.yyyy HH:mm:ss")
                        }
                        if ($coreXml -match "<dcterms:modified[^>]*>([^<]+)</dcterms:modified>") {
                            $dtM = [datetime]::Parse($matches[1]).ToUniversalTime().AddHours($tzOffsetHours)
                            $xmlModified = $dtM.ToString("dd.MM.yyyy HH:mm:ss")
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
                } catch {
                    $xmlCreated = "Ошибка чтения"
                }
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
