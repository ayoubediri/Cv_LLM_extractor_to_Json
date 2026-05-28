import { useCallback, useRef, useState } from "react";
import { Upload, FileText, X } from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

interface UploadZoneProps {
  onFileSelect: (file: File) => void;
  isLoading: boolean;
  selectedFile: File | null;
  onClear: () => void;
}

export function UploadZone({
  onFileSelect,
  isLoading,
  selectedFile,
  onClear,
}: UploadZoneProps) {
  const [isDragOver, setIsDragOver] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  const handleDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(true);
  }, []);

  const handleDragLeave = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
  }, []);

  const handleDrop = useCallback(
    (e: React.DragEvent) => {
      e.preventDefault();
      setIsDragOver(false);
      const file = e.dataTransfer.files[0];
      if (file && file.type === "application/pdf") {
        onFileSelect(file);
      }
    },
    [onFileSelect]
  );

  const handleChange = useCallback(
    (e: React.ChangeEvent<HTMLInputElement>) => {
      const file = e.target.files?.[0];
      if (file) {
        onFileSelect(file);
      }
    },
    [onFileSelect]
  );

  const formatSize = (bytes: number) => {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  };

  return (
    <div className="space-y-4">
      <div
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => !isLoading && inputRef.current?.click()}
        className={cn(
          "relative flex flex-col items-center justify-center gap-4 rounded-xl border-2 border-dashed p-10 transition-all duration-300 cursor-pointer",
          "border-border/40 hover:border-border/80",
          isDragOver && "drop-active border-solid",
          isLoading && "pointer-events-none opacity-60",
          !selectedFile && "min-h-[220px]"
        )}
      >
        <input
          ref={inputRef}
          type="file"
          accept=".pdf"
          onChange={handleChange}
          className="hidden"
          disabled={isLoading}
        />

        {!selectedFile ? (
          <>
            <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-accent-blue/10">
              <Upload className="h-8 w-8 text-accent-blue" />
            </div>
            <div className="text-center">
              <p className="text-base font-medium text-foreground">
                Drop your CV here or{" "}
                <span className="text-accent-blue underline underline-offset-4">
                  browse
                </span>
              </p>
              <p className="mt-1 text-sm text-muted-foreground">
                Supports PDF files only
              </p>
            </div>
          </>
        ) : (
          <div className="flex w-full items-center gap-4">
            <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-accent-purple/10">
              <FileText className="h-6 w-6 text-accent-purple" />
            </div>
            <div className="min-w-0 flex-1">
              <p className="truncate text-sm font-medium text-foreground">
                {selectedFile.name}
              </p>
              <p className="text-xs text-muted-foreground">
                {formatSize(selectedFile.size)}
              </p>
            </div>
            {!isLoading && (
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  onClear();
                }}
                className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-muted-foreground transition-colors hover:bg-destructive/10 hover:text-destructive"
              >
                <X className="h-4 w-4" />
              </button>
            )}
          </div>
        )}
      </div>

      <Button
        onClick={(e) => {
          e.stopPropagation();
          if (selectedFile) {
            const form = new FormData();
            form.append("file", selectedFile);
            window.dispatchEvent(
              new CustomEvent("parse-cv", { detail: form })
            );
          }
        }}
        disabled={!selectedFile || isLoading}
        className="w-full h-11 text-sm font-semibold bg-gradient-to-r from-accent-blue to-accent-purple text-white border-0 hover:opacity-90 transition-opacity"
      >
        {isLoading ? (
          <span className="flex items-center gap-2">
            <span className="h-4 w-4 animate-spin-slow rounded-full border-2 border-white/30 border-t-white" />
            Parsing CV...
          </span>
        ) : (
          "Parse CV"
        )}
      </Button>
    </div>
  );
}
